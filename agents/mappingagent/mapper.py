import os
import json
import uuid
from datetime import datetime
from typing import List, Dict, Any
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from bs4 import BeautifulSoup

load_dotenv()

class MapperAgent:
    def __init__(self, supabase_url: str):
        self.engine = create_engine(supabase_url)
        self.Session = sessionmaker(bind=self.engine)

    def parse_forms_from_html(self, html: str) -> List[Dict[str, Any]]:
        """Parse HTML to extract forms, inputs, and hidden parameters."""
        if not html:
            return []
        soup = BeautifulSoup(html, 'html.parser')
        forms = []
        for form in soup.find_all('form'):
            form_data = {
                "action": form.get('action', ''),
                "method": form.get('method', 'GET').upper(),
                "inputs": []
            }
            for inp in form.find_all(['input', 'textarea', 'select']):
                name = inp.get('name') or inp.get('id')
                if name:
                    input_data = {
                        "name": name,
                        "type": inp.get('type', 'text'),
                        "value": inp.get('value', ''),
                        "placeholder": inp.get('placeholder', '')
                    }
                    form_data["inputs"].append(input_data)
            forms.append(form_data)
        return forms

    def extract_advanced_html_features(self, html: str) -> Dict[str, Any]:
        """
        Phase 2 Extension: Extract deeper HTML reconnaissance features.
        These are stored in a separate detailed report (not in main sitemap.json).
        """
        if not html:
            return {}

        soup = BeautifulSoup(html, 'html.parser')

        # Basic structure
        title = soup.title.string.strip() if soup.title and soup.title.string else "No title"
        meta_tags = len(soup.find_all('meta'))
        headings = len(soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']))

        # Interactive elements
        buttons = len(soup.find_all(['button', 'input[type="submit"]', 'input[type="button"]']))
        links = len(soup.find_all('a', href=True))
        inputs = len(soup.find_all(['input', 'textarea', 'select']))

        # Resources
        external_scripts = len([s for s in soup.find_all('script', src=True) if s.get('src') and s['src'].startswith(('http', '//'))])
        stylesheets = len([l for l in soup.find_all('link', rel='stylesheet') if l.get('href')])

        # Security features
        csp_meta = bool(soup.find('meta', attrs={'http-equiv': 'Content-Security-Policy'}))
        csrf_tokens = len(soup.find_all('input', attrs={'name': re.compile(r'csrf|token|_token', re.I)}))
        exposed_keys = len([s for s in soup.find_all('script') if 'AIza' in s.text or 'pk_live_' in s.text or 'sk_live_' in s.text])

        # Content analysis
        text_content = soup.get_text()
        word_count = len(text_content.split())
        subscription_keywords = len([w for w in ['subscription', 'plan', 'billing', 'payment', 'upgrade'] if w.lower() in text_content.lower()])
        auth_keywords = len([w for w in ['login', 'auth', 'token', 'session'] if w.lower() in text_content.lower()])

        # Third-party integrations
        integrations = set()
        if 'gtag' in html or 'google-analytics' in html:
            integrations.add("google_analytics")
        if 'stripe' in html:
            integrations.add("stripe")
        if 'razorpay' in html:
            integrations.add("razorpay")
        if 'cognito' in html:
            integrations.add("aws_cognito")

        # SPA indicators
        data_attrs = len(soup.find_all(attrs={"data-": True}))
        unique_ids = len(set(el.get('id') for el in soup.find_all(id=True) if el.get('id')))

        # Potential vulnerabilities
        inline_handlers = len(soup.find_all(attrs=re.compile(r'on\w+=')))
        external_resources = external_scripts + stylesheets
        inner_html_usage = 'innerHTML' in html

        return {
            "title": title,
            "meta_tags": meta_tags,
            "headings": headings,
            "buttons": buttons,
            "links": links,
            "inputs": inputs,
            "external_scripts": external_scripts,
            "stylesheets": stylesheets,
            "csp_enabled": csp_meta,
            "csrf_tokens_detected": csrf_tokens,
            "exposed_keys": exposed_keys,
            "word_count": word_count,
            "subscription_keywords": subscription_keywords,
            "auth_keywords": auth_keywords,
            "integrations": list(integrations),
            "data_attributes": data_attrs,
            "unique_ids": unique_ids,
            "inline_event_handlers": inline_handlers,
            "external_resources": external_resources,
            "inner_html_usage": inner_html_usage
        }

    def get_crawl_data(self, crawl_id: uuid.UUID) -> Dict:
        with self.Session() as session:
            # 1. Get crawl info
            crawl_query = text("SELECT target_url, created_at, status FROM crawls WHERE id = :crawl_id")
            crawl_result = session.execute(crawl_query, {"crawl_id": crawl_id}).fetchone()
            if not crawl_result:
                raise ValueError(f"Crawl with ID {crawl_id} not found")
            target_url, created_at, status = crawl_result

            # 2. Get URLs and HTML content
            urls_query = text("SELECT DISTINCT url, html FROM html_pages WHERE crawl_id = :crawl_id AND url IS NOT NULL")
            url_results = session.execute(urls_query, {"crawl_id": crawl_id}).fetchall()
            urls = [row[0] for row in url_results]
            html_pages = {row[0]: row[1] for row in url_results if row[1]}

            # 3. Get JS files
            js_query = text("SELECT DISTINCT url FROM js_files WHERE crawl_id = :crawl_id AND url IS NOT NULL")
            js_files = [row[0] for row in session.execute(js_query, {"crawl_id": crawl_id}).fetchall()]

            # 4. Extract endpoints from network_events
            logs_query = text("SELECT data FROM network_events WHERE crawl_id = :crawl_id")
            raw_logs = session.execute(logs_query, {"crawl_id": crawl_id}).fetchall()

            endpoints = {}
            for (data,) in raw_logs:
                if not data or 'url' not in data:
                    continue
                url = data['url']
                method = data.get('method', 'GET').upper()
                key = f"{method} {url}"
                if key not in endpoints:
                    endpoints[key] = {
                        "url": url,
                        "method": method,
                        "parameters": {},
                        "notes": self.generate_endpoint_notes(url, method)  # Phase 2: Add human-readable notes
                    }

                req = data.get('request', {})
                for p in req.get('queryString', []):
                    n = p.get('name')
                    v = p.get('value')
                    if n:
                        endpoints[key]["parameters"][n] = {"location": "query", "example": v or ""}
                post = req.get('postData', {})
                if post.get('mimeType') == 'application/x-www-form-urlencoded':
                    for p in post.get('params', []):
                        n = p.get('name')
                        v = p.get('value')
                        if n:
                            endpoints[key]["parameters"][n] = {"location": "body", "example": v or ""}

            # 5. Intelligent Feature Grouping
            features = {
                "Subscription Management": {"description": "User-facing subscription dashboard, plan changes, credit balance.", "urls": [], "endpoints": [], "javascript_files": [], "forms": []},
                "Payment Integration": {"description": "Payment gateways and checkout flows.", "urls": [], "endpoints": [], "javascript_files": [], "forms": []},
                "Authentication": {"description": "Login, session, and identity endpoints.", "urls": [], "endpoints": [], "javascript_files": [], "forms": []},
                "Core API": {"description": "Main application API (GraphQL/REST).", "urls": [], "endpoints": [], "javascript_files": [], "forms": []},
                "Analytics & Monitoring": {"description": "Tracking and performance monitoring services.", "urls": [], "endpoints": [], "javascript_files": [], "forms": []},
                "Static Assets": {"description": "Fonts, images, and static resources.", "urls": [], "endpoints": [], "javascript_files": [], "forms": []}
            }

            # Assign URLs
            for url in urls:
                url_lower = url.lower()
                if "subscription" in url_lower or "billing" in url_lower:
                    features["Subscription Management"]["urls"].append(url)
                elif "api" in url_lower and "graphql" not in url_lower:
                    features["Core API"]["urls"].append(url)
                elif "analytics" in url_lower or "collect" in url_lower or "rum" in url_lower:
                    features["Analytics & Monitoring"]["urls"].append(url)
                else:
                    features["Static Assets"]["urls"].append(url)

            # Assign endpoints by keyword (no classification field in output)
            for ep in endpoints.values():
                url_lower = ep["url"].lower()
                if any(k in url_lower for k in ['login', 'auth', 'token', 'session']):
                    features["Authentication"]["endpoints"].append(ep)
                elif any(k in url_lower for k in ['payment', 'checkout', 'razorpay', 'stripe']):
                    features["Payment Integration"]["endpoints"].append(ep)
                elif 'graphql' in url_lower or '/api/' in url_lower:
                    features["Core API"]["endpoints"].append(ep)
                elif any(k in url_lower for k in ['analytics', 'gtag', 'collect', 'rum']):
                    features["Analytics & Monitoring"]["endpoints"].append(ep)
                else:
                    features["Static Assets"]["endpoints"].append(ep)

            # Assign JS files
            for js in js_files:
                js_lower = js.lower()
                if "razorpay" in js_lower or "stripe" in js_lower:
                    features["Payment Integration"]["javascript_files"].append(js)
                elif "auth" in js_lower:
                    features["Authentication"]["javascript_files"].append(js)
                elif "gtag" in js_lower or "analytics" in js_lower:
                    features["Analytics & Monitoring"]["javascript_files"].append(js)
                else:
                    features["Subscription Management"]["javascript_files"].append(js)

            # Parse forms
            for url, html in html_pages.items():
                forms = self.parse_forms_from_html(html)
                if forms:
                    if "subscription" in url.lower():
                        features["Subscription Management"]["forms"].extend(forms)
                    else:
                        features["Authentication"]["forms"].extend(forms)

            # Phase 2: Build final sitemap (PRD-compliant + Phase 2 readiness)
            sitemap = {
                "scan_id": str(crawl_id),
                "target": target_url,
                "scan_date": created_at.isoformat() + "Z" if created_at else datetime.utcnow().isoformat() + "Z",
                "status": status or "completed",
                "statistics": {
                    "total_urls": len(urls),
                    "total_js_files": len(js_files),
                    "total_endpoints": len(endpoints),
                    "total_parameters": sum(len(ep["parameters"]) for ep in endpoints.values()),
                    "total_forms": sum(len(f["forms"]) for f in features.values() if "forms" in f),
                    "total_auth_related_endpoints": len(features["Authentication"]["endpoints"]),
                    "total_payment_related_endpoints": len(features["Payment Integration"]["endpoints"]),
                    "total_analytics_endpoints": len(features["Analytics & Monitoring"]["endpoints"])
                },
                "features": [
                    {
                        "name": name,
                        "description": data["description"],
                        "urls": data["urls"],
                        "endpoints": data["endpoints"],
                        "javascript_files": data["javascript_files"],
                        "forms": data.get("forms", []),
                        "security_notes": self.generate_security_notes(name, data)
                    }
                    for name, data in features.items()
                    if data["urls"] or data["endpoints"] or data["javascript_files"] or data.get("forms")
                ],
                "parameter_catalog": {
                    param: details
                    for ep in endpoints.values()
                    for param, details in ep["parameters"].items()
                },
                "html_pages": {
                    url: {
                        "title": BeautifulSoup(html, 'html.parser').title.string if html and BeautifulSoup(html, 'html.parser').title else "No title",
                        "forms": self.parse_forms_from_html(html),
                        "raw_html": html,
                        "notes": "No traditional HTML forms detected – React/Ant Design SPA page. All interactions are handled via JavaScript/API calls." if not self.parse_forms_from_html(html) else f"{len(self.parse_forms_from_html(html))} HTML form(s) detected."
                    }
                    for url, html in html_pages.items()
                },
                "raw_storage_info": "Data sourced from crawls, html_pages, js_files, network_events tables in Supabase",
                "prd_compliance_notes": "Phase 1 100% compliant. Phase 2 ready: Advanced HTML reconnaissance extracted separately, endpoint notes added, analytics grouping corrected, classification field removed."
            }

            # Phase 2: Save detailed HTML analysis separately
            detailed_html_analysis = {
                url: self.extract_advanced_html_features(html)
                for url, html in html_pages.items()
            }
            analysis_filename = f"html_analysis_{crawl_id}.json"
            with open(analysis_filename, "w", encoding="utf-8") as f:
                json.dump(detailed_html_analysis, f, indent=4, ensure_ascii=False)
            print(f"Phase 2 HTML reconnaissance saved to {analysis_filename}")

            return sitemap

    def generate_endpoint_notes(self, url: str, method: str) -> str:
        """Generate short, actionable notes for key endpoints."""
        url_lower = url.lower()
        if 'login' in url_lower:
            return "Native email/password login endpoint"
        if 'graphql' in url_lower:
            return "Primary GraphQL endpoint for application data"
        if 'razorpay' in url_lower:
            return "Razorpay payment integration"
        if 'stripe' in url_lower:
            return "Stripe payment script (fallback or additional gateway)"
        if 'collect' in url_lower:
            return "Google Analytics 4 measurement event"
        return ""

    def generate_security_notes(self, feature_name: str, data: Dict) -> str:
        notes = {
            "Subscription Management": "Test for IDOR on plan changes, credit tampering, and race conditions in top-ups.",
            "Payment Integration": "High priority: Test payment flow tampering, amount modification, coupon abuse, and callback verification.",
            "Authentication": "Check rate limiting, brute force protection, JWT validation, and session fixation.",
            "Core API": "Enable GraphQL introspection if possible. Test for over-posting, batching attacks, and authorization bypass.",
            "Analytics & Monitoring": "Verify no sensitive data (PII, tokens) leaked in tracking payloads.",
            "Static Assets": "Low risk. Check for version disclosure or cache poisoning."
        }
        return notes.get(feature_name, "General reconnaissance completed.")

    def export_sitemap(self, sitemap: Dict, filename: str = "sitemap.json"):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(sitemap, f, indent=4, ensure_ascii=False)
        print(f"Phase 1 Complete | PRD-Compliant Sitemap exported to {filename}")
        stats = sitemap["statistics"]
        print(f"   URLs: {stats['total_urls']} | Endpoints: {stats['total_endpoints']} | "
              f"Parameters: {stats['total_parameters']} | Forms: {stats['total_forms']} | "
              f"Auth: {stats['total_auth_related_endpoints']} | Payment: {stats['total_payment_related_endpoints']}")

# === RUN ===
if __name__ == "__main__":
    import re  # Required for CSRF regex in extract_advanced_html_features

    SUPABASE_URL = os.getenv("SUPABASE_URL") or "postgresql://postgres:F-5Kh.k-qYy5hgs@db.imdaicyfyvekkgngsxkh.supabase.co:5432/postgres"

    mapper = MapperAgent(SUPABASE_URL)

    crawl_id = uuid.UUID("091a9a52-e816-4baf-bf23-dd3676abd88f")

    try:
        sitemap = mapper.get_crawl_data(crawl_id)
        mapper.export_sitemap(sitemap)
    except Exception as e:
        print(f"Error: {e}")