import json
import re
from bs4 import BeautifulSoup

def extract_html_features(html_content):
    """Extract features from HTML source code"""
    soup = BeautifulSoup(html_content, 'html.parser')
    features = {}
    
    # 1. Page Structure Analysis
    features['page_structure'] = {
        'title': soup.title.string if soup.title else 'No title',
        'meta_tags': len(soup.find_all('meta')),
        'headings': {
            'h1': len(soup.find_all('h1')),
            'h2': len(soup.find_all('h2')),
            'h3': len(soup.find_all('h3')),
            'h4': len(soup.find_all('h4')),
            'h5': len(soup.find_all('h5')),
            'h6': len(soup.find_all('h6'))
        }
    }
    
    # 2. Interactive Elements
    features['interactive_elements'] = {
        'buttons': len(soup.find_all('button')),
        'links': len(soup.find_all('a')),
        'forms': len(soup.find_all('form')),
        'inputs': len(soup.find_all('input')),
        'selects': len(soup.find_all('select')),
        'textareas': len(soup.find_all('textarea'))
    }
    
    # 3. JavaScript and CSS Analysis
    scripts = soup.find_all('script')
    stylesheets = soup.find_all('link', rel='stylesheet')
    
    features['resources'] = {
        'inline_scripts': len([s for s in scripts if s.string]),
        'external_scripts': len([s for s in scripts if s.get('src')]),
        'external_stylesheets': len(stylesheets),
        'inline_styles': len(soup.find_all('style'))
    }
    
    # 4. Security-Relevant Features
    features['security_features'] = {
        'csp_meta': bool(soup.find('meta', {'http-equiv': 'Content-Security-Policy'})),
        'viewport_meta': bool(soup.find('meta', {'name': 'viewport'})),
        'csrf_tokens': len(re.findall(r'csrf[_-]?token', html_content, re.IGNORECASE)),
        'api_keys_exposed': len(re.findall(r'["\']?(?:api[_-]?key|access[_-]?token)["\']?\s*[:=]\s*["\'][^"\']+["\']', html_content, re.IGNORECASE))
    }
    
    # 5. Content Analysis
    text_content = soup.get_text()
    features['content_analysis'] = {
        'total_text_length': len(text_content),
        'word_count': len(text_content.split()),
        'subscription_keywords': len(re.findall(r'\b(?:subscription|plan|billing|payment|credit|balance|upgrade|downgrade)\b', text_content, re.IGNORECASE)),
        'auth_keywords': len(re.findall(r'\b(?:login|logout|signin|signup|register|password|email|username)\b', text_content, re.IGNORECASE))
    }
    
    # 6. Third-party Integrations
    features['third_party_integrations'] = {
        'google_analytics': 'google-analytics' in html_content or 'gtag' in html_content,
        'stripe': 'stripe' in html_content.lower(),
        'razorpay': 'razorpay' in html_content.lower(),
        'aws_services': 'amazonaws.com' in html_content,
        'social_logins': any(service in html_content.lower() for service in ['google', 'facebook', 'twitter', 'github'])
    }
    
    # 7. Data Attributes and IDs (React/SPA specific)
    features['spa_features'] = {
        'react_elements': len(re.findall(r'data-react', html_content, re.IGNORECASE)),
        'data_attributes': len(re.findall(r'data-[a-zA-Z-]+', html_content)),
        'unique_ids': len(set(re.findall(r'id=["\']([^"\']+)["\']', html_content))),
        'class_names': len(set(re.findall(r'class=["\']([^"\']+)["\']', html_content)))
    }
    
    # 8. Potential Vulnerabilities
    features['potential_vulnerabilities'] = {
        'inline_event_handlers': len(re.findall(r'on\w+\s*=', html_content, re.IGNORECASE)),
        'eval_usage': 'eval(' in html_content,
        'document_write': 'document.write' in html_content,
        'innerHTML_usage': 'innerHTML' in html_content,
        'external_resources': len(re.findall(r'https?://(?!dev\.vox\.snappod\.ai)', html_content))
    }
    
    return features

def main():
    # Load sitemap
    with open('sitemap.json', 'r', encoding='utf-8') as f:
        sitemap = json.load(f)
    
    print("=== HTML FEATURE EXTRACTION ===")
    
    # Extract HTML pages
    html_pages = sitemap.get('html_pages', {})
    
    if not html_pages:
        print("No HTML pages found in sitemap")
        return
    
    # Analyze each HTML page
    for url, page_data in html_pages.items():
        print(f"\nAnalyzing: {url}")
        
        raw_html = page_data.get('raw_html', '')
        if not raw_html:
            print("  No raw HTML content found")
            continue
        
        # Extract features
        features = extract_html_features(raw_html)
        
        # Display results
        print(f"  Page Structure:")
        print(f"    Title: {features['page_structure']['title']}")
        print(f"    Meta tags: {features['page_structure']['meta_tags']}")
        print(f"    Headings: {sum(features['page_structure']['headings'].values())}")
        
        print(f"  Interactive Elements:")
        interactive = features['interactive_elements']
        print(f"    Buttons: {interactive['buttons']}")
        print(f"    Links: {interactive['links']}")
        print(f"    Forms: {interactive['forms']}")
        print(f"    Inputs: {interactive['inputs']}")
        
        print(f"  Resources:")
        resources = features['resources']
        print(f"    External scripts: {resources['external_scripts']}")
        print(f"    Inline scripts: {resources['inline_scripts']}")
        print(f"    Stylesheets: {resources['external_stylesheets']}")
        
        print(f"  Security Features:")
        security = features['security_features']
        print(f"    CSP meta tag: {security['csp_meta']}")
        print(f"    CSRF tokens: {security['csrf_tokens']}")
        print(f"    Exposed API keys: {security['api_keys_exposed']}")
        
        print(f"  Content Analysis:")
        content = features['content_analysis']
        print(f"    Word count: {content['word_count']}")
        print(f"    Subscription keywords: {content['subscription_keywords']}")
        print(f"    Auth keywords: {content['auth_keywords']}")
        
        print(f"  Third-party Integrations:")
        integrations = features['third_party_integrations']
        active_integrations = [k for k, v in integrations.items() if v]
        print(f"    Active: {', '.join(active_integrations) if active_integrations else 'None'}")
        
        print(f"  SPA Features:")
        spa = features['spa_features']
        print(f"    React elements: {spa['react_elements']}")
        print(f"    Data attributes: {spa['data_attributes']}")
        print(f"    Unique IDs: {spa['unique_ids']}")
        
        print(f"  Potential Vulnerabilities:")
        vulns = features['potential_vulnerabilities']
        print(f"    Inline event handlers: {vulns['inline_event_handlers']}")
        print(f"    External resources: {vulns['external_resources']}")
        print(f"    innerHTML usage: {vulns['innerHTML_usage']}")
        
        # Save detailed analysis
        with open(f'html_analysis_{url.replace("https://", "").replace("/", "_")}.json', 'w', encoding='utf-8') as f:
            json.dump(features, f, indent=2, ensure_ascii=False)
        
        print(f"  Detailed analysis saved to html_analysis_{url.replace('https://', '').replace('/', '_')}.json")

if __name__ == "__main__":
    main()