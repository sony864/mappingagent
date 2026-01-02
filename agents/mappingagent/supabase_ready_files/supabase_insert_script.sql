-- Supabase Insert Script
-- Execute this in Supabase SQL Editor

CREATE TABLE IF NOT EXISTS analysis_outputs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    crawl_id UUID NOT NULL,
    output_type VARCHAR(50) NOT NULL,
    filename VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    file_size INTEGER,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size) VALUES (
    '091a9a52-e816-4baf-bf23-dd3676abd88f',
    'sitemap',
    'sitemap.json',
    '{
    "scan_id": "091a9a52-e816-4baf-bf23-dd3676abd88f",
    "target": "https://dev.vox.snappod.ai/managesubscription",
    "scan_date": "2026-01-02T10:21:00.541218+00:00Z",
    "status": "success",
    "statistics": {
        "total_urls": 1,
        "total_js_files": 7,
        "total_endpoints": 50,
        "total_parameters": 0,
        "total_forms": 0,
        "total_auth_related_endpoints": 17,
        "total_payment_related_endpoints": 3,
        "total_analytics_endpoints": 9
    },
    "features": [
        {
            "name": "Subscription Management",
            "description": "User-facing subscription dashboard, plan changes, credit balance.",
            "urls": [
                "https://dev.vox.snappod.ai/managesubscription"
            ],
            "endpoints": [],
            "javascript_files": [
                "https://dev.vox.snappod.ai/assets/index-ZwNYq7j1.js",
                "https://dev.vox.snappod.ai/assets/ui-D0wBapAD.js",
                "https://dev.vox.snappod.ai/assets/vendor-DeqkGhWy.js"
            ],
            "forms": [],
            "security_notes": "Test for IDOR on plan changes, credit tampering, and race conditions in top-ups."
        },
        {
            "name": "Payment Integration",
            "description": "Payment gateways and checkout flows.",
            "urls": [],
            "endpoints": [
                {
                    "url": "https://checkout.razorpay.com/v1/checkout.js",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Razorpay payment integration"
                },
                {
                    "url": "https://js.stripe.com/basil/stripe.js",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Stripe payment script (fallback or additional gateway)"
                },
                {
                    "url": "https://js.stripe.com/v3/m-outer-3437aaddcdf6922d623e172c2d6f9278.html",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Stripe payment script (fallback or additional gateway)"
                }
            ],
            "javascript_files": [
                "https://checkout.razorpay.com/v1/checkout.js",
                "https://js.stripe.com/basil/stripe.js"
            ],
            "forms": [],
            "security_notes": "High priority: Test payment flow tampering, amount modification, coupon abuse, and callback verification."
        },
        {
            "name": "Authentication",
            "description": "Login, session, and identity endpoints.",
            "urls": [],
            "endpoints": [
                {
                    "url": "https://dev.vox.snappod.ai/assets/auth-BMexoms7.js",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://api.razorpay.com/v1/checkout/public?traffic_env=production&build=5647641b3e3c2c1f73937fd43f4080fc8571a65e&build_v1=ad4a7bf67b89ee0057f24e794a8a4696fe205bab&checkout_v2=1&new_session=1&unified_session_id=RyyW67DE9I8vMH",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Razorpay payment integration"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_s=1&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&dp=%2Flogin&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&sid=1767349263&sct=1&seg=0&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=page_view&_fv=1&_nsi=1&_ss=1&_ee=1&ep.anonymize_ip=true&ep.environment=production&tfd=1952",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AAAAAAQ&_s=2&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&dp=%2Flogin&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&sid=1767349263&sct=1&seg=1&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=page_view&_ee=1&ep.anonymize_ip=true&ep.environment=production&_et=9&tfd=1968",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AEAAAAQ&_s=3&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&sid=1767349263&sct=1&seg=1&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=scroll&ep.anonymize_ip=true&epn.percent_scrolled=90&_et=4&tfd=6979",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AEEAAAQ&_s=4&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&sid=1767349263&sct=1&seg=1&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=form_start&ep.anonymize_ip=true&ep.form_id=&ep.form_name=&ep.form_destination=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&epn.form_length=5&ep.first_field_id=login-email&ep.first_field_name=&ep.first_field_type=email&epn.first_field_position=1&_et=11360&tfd=18334",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/auth/native/login",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/auth/native/login",
                    "method": "OPTIONS",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/google-drive/token",
                    "method": "OPTIONS",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/google-drive/token",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dataplane.rum.us-east-1.amazonaws.com/appmonitors/1774f87d-86a8-46d7-979c-68da0c8f6f2e?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=13c4d9e9d8de5576af484c61e7a325f1f0ec800a660cff34db088887a275803b&X-Amz-Credential=ASIAS252WGZQY4UZ3TL5%2F20260102%2Fus-east-1%2Frum%2Faws4_request&X-Amz-Date=20260102T102131Z&X-Amz-Expires=60&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEDMaCXVzLWVhc3QtMSJIMEYCIQCVvGH8TIPlLsRPk5r1srxxRID1VupC7nv1aRi%2BvlfgXAIhAKRmojHKc5AjJz7%2F%2B8dhzIrKfIDIyujDOzKyoQfiGcIsKrYFCPv%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEQABoMMTk1Mjc1NjY3MDQxIgxYtIS3SJgq4G83aWwqigVr0znvvYOKO%2BHo9OkFF1EpNsmdGeQO4wstDukw9y0vsCDjzIAR9vxqpnJpuCSdLz1S2rdckkikTTx%2BJ46kwZq%2FITEIISi9Znh3jH%2F%2B6FnE6pUsp3AwQoiyZ9MwfxjB%2BXg%2FRNdhaKf%2BtxN1KgwhzxS9jwYht7rYS1%2F1%2BGTkY9Gp9FDxpdXe0Uc9fcdiXNouPab1819KOjfpJF%2FA6fvlfVKB6AWrp24LHMHJRgCWU5UOOTzxAwOY5ECA9fIDS50%2FBtt1qfQbsBx9F5Bz3Nq9c6GbBmw%2BFrdHmUvbzqhn%2FQvcc80PO4ULkLRwqEIOjamGZO%2BugIzFJadIDEI5KSTNE5T2JLSIIUsR5n%2FzipuNBy2LDBRDD5Zl2NP8Y%2FKbmXdDFsm%2BYgwRcqMUkI7qIyKBL8SAu03aJNn4dEafCB9h18X1ONUY5U8dkWmAlHHwwgZeAVwoa3CS4tLEneS1GASRGENixSAOAErESFsquLZZsV%2F9sJX8EJ934gKHlogCdQ278pbOSVJC0Om2BBqCTXnxBIy0WayHxeiHJGFOWZlf1epVfifD5zh8chIf1urCaJec%2FfATa7KPlulcc67k4XWVzJyLJ8npa1irMz9P3zQc%2Bs%2Fst%2FpFw65DYLZdRoeR6afVRUNE9AfXQ%2BY%2BEQWK3EHZymuA%2B6jWEnomCIXTC3G5LBgaM2B1SgiJu%2Bp1gf6FnucgGDxHaTufQOGSS3c1wAVpPn1lmD08JFMan6TrIJhQ9wk5umnJheoC6HdH8jjC4JSncLFV720Dazno%2BiLn7cgB5FevNGO2wqSRLpdlV2ECEjG7OPuxE5S2%2FaZdrRReLlqsO3uY6azRAWfeWbR%2F49kpgCJrd0Q0LCsa8SwurTCRuN7KBjreAt3rGQEqwwRPY1fo4jp9JUE3vbSdJnL3tCMD71QS94EAG82BWqtD5ijeg2OwkFgD002AJx7h3ldovsOi4yZ5kW1vCnyBZhs9aWwvHzkNhdbTL6vfJK9vH38p9VghiSWoo%2B%2BO86y6LL1GoZi%2FhYNTiIUlQ8hW2JhTzTS0sm7Uju91ku9verO6x%2FgeDhKOaVSJTwcqMbW3qNZchdn0kTBMDzYBHtAQCqDnIcLBbH%2B8yGYCQCQXApr%2B4mAfRK6NYdgtKymsVfar6F2AZmDdAzyya14UpPkMePxAgL2KULQ%2Bz1t9BSOmZckPYv2WAWRmEUARb3B9QPOkIvit9UGZb0aZ6UiYbguGEhTSFIWNaRWdaIsQieHHF5saesBUhlCX%2BEPEL9fetwKrR5pY4XaHWpORLnKgsq6U2wiIiLWSuiOscid%2FvF7si6VWe424rqq20gbWT8SvbIw%2FZVlnpiHJtpKA&X-Amz-Signature=864e85fa8be6853892abe5203f89eb6b738158bee5f17e3688313455c045b02d&X-Amz-SignedHeaders=content-type%3Bhost",
                    "method": "POST",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://api.razorpay.com/v1/checkout/public?traffic_env=production&build=5647641b3e3c2c1f73937fd43f4080fc8571a65e&build_v1=ad4a7bf67b89ee0057f24e794a8a4696fe205bab&checkout_v2=1&new_session=1&rzp_device_id=1.c3ab47dbfdaec8a74df4aad51e986904a9167395.1767349263182.62036024&unified_session_id=RyyW67DE9I8vMH",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Razorpay payment integration"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AAAAAAQ&_s=2&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&dp=%2Flogin&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&sid=1767349263&sct=1&seg=1&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=page_view&_ee=1&ep.anonymize_ip=true&ep.environment=production&_et=9&tfd=1968",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_s=1&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&dp=%2Flogin&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&sid=1767349263&sct=1&seg=0&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=page_view&_fv=1&_nsi=1&_ss=1&_ee=1&ep.anonymize_ip=true&ep.environment=production&tfd=1952",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AEAAAAQ&_s=3&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&sid=1767349263&sct=1&seg=1&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=scroll&ep.anonymize_ip=true&epn.percent_scrolled=90&_et=4&tfd=6979",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AEEAAAQ&_s=4&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&sid=1767349263&sct=1&seg=1&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=form_start&ep.anonymize_ip=true&ep.form_id=&ep.form_name=&ep.form_destination=https%3A%2F%2Fdev.vox.snappod.ai%2Flogin&epn.form_length=5&ep.first_field_id=login-email&ep.first_field_name=&ep.first_field_type=email&epn.first_field_position=1&_et=11360&tfd=18334",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                },
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/auth/native/login",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Native email/password login endpoint"
                }
            ],
            "javascript_files": [
                "https://dev.vox.snappod.ai/assets/auth-BMexoms7.js"
            ],
            "forms": [],
            "security_notes": "Check rate limiting, brute force protection, JWT validation, and session fixation."
        },
        {
            "name": "Core API",
            "description": "Main application API (GraphQL/REST).",
            "urls": [],
            "endpoints": [
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/graphql",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Primary GraphQL endpoint for application data"
                },
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/graphql",
                    "method": "OPTIONS",
                    "parameters": {},
                    "notes": "Primary GraphQL endpoint for application data"
                },
                {
                    "url": "https://dev-api.vox.snappod.ai/api/snappod/v1/graphql",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Primary GraphQL endpoint for application data"
                }
            ],
            "javascript_files": [],
            "forms": [],
            "security_notes": "Enable GraphQL introspection if possible. Test for over-posting, batching attacks, and authorization bypass."
        },
        {
            "name": "Analytics & Monitoring",
            "description": "Tracking and performance monitoring services.",
            "urls": [],
            "endpoints": [
                {
                    "url": "https://www.googletagmanager.com/gtag/js?id=G-HPFNSR0S71",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dataplane.rum.us-east-1.amazonaws.com/appmonitors/1774f87d-86a8-46d7-979c-68da0c8f6f2e",
                    "method": "OPTIONS",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dataplane.rum.us-east-1.amazonaws.com/appmonitors/1774f87d-86a8-46d7-979c-68da0c8f6f2e",
                    "method": "POST",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349263422&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AAAAAAQ&_s=5&tag_exp=103116026~103200004~104527906~104528500~104684208~104684211~105391252~115497441~115583767~115616986~115938466~115938468~116184927~116184929~116251938~116251940&dp=%2Fwelcome-to-snappod-ai&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Fwelcome-to-snappod-ai&sid=1767349263&sct=1&seg=1&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=page_view&_ee=1&ep.anonymize_ip=true&ep.environment=production&_et=15655&tfd=29554",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Google Analytics 4 measurement event"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349291540&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AAAAAAQ&_s=1&tag_exp=103116026~103200004~104527907~104528500~104684208~104684211~105391253~115497441~115583767~115616985~115938466~115938468~116184927~116184929~116251938~116251940&dp=%2Fmanagesubscription&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Fmanagesubscription&sid=1767349263&sct=1&seg=1&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=page_view&_ee=1&ep.anonymize_ip=true&ep.environment=production&_et=1&tfd=6021",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Google Analytics 4 measurement event"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349291540&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AEAAAAQ&_s=2&tag_exp=103116026~103200004~104527907~104528500~104684208~104684211~105391253~115497441~115583767~115616985~115938466~115938468~116184927~116184929~116251938~116251940&sid=1767349263&sct=1&seg=1&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Fmanagesubscription&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=scroll&ep.anonymize_ip=true&epn.percent_scrolled=90&_et=5195&tfd=11215",
                    "method": "POST",
                    "parameters": {},
                    "notes": "Google Analytics 4 measurement event"
                },
                {
                    "url": "https://dataplane.rum.us-east-1.amazonaws.com/appmonitors/1774f87d-86a8-46d7-979c-68da0c8f6f2e",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349291540&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AAAAAAQ&_s=1&tag_exp=103116026~103200004~104527907~104528500~104684208~104684211~105391253~115497441~115583767~115616985~115938466~115938468~116184927~116184929~116251938~116251940&dp=%2Fmanagesubscription&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Fmanagesubscription&sid=1767349263&sct=1&seg=1&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=page_view&_ee=1&ep.anonymize_ip=true&ep.environment=production&_et=1&tfd=6021",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Google Analytics 4 measurement event"
                },
                {
                    "url": "https://www.google-analytics.com/g/collect?v=2&tid=G-HPFNSR0S71&gtm=45je5ca1h1v9234688389za200zd9234688389&_p=1767349291540&gcd=13l3l3l3l1l1&npa=0&dma=0&cid=929018439.1767349264&ul=en-us&sr=1280x720&uaa=x86&uab=64&uafvl=Chromium%3B143.0.7499.4%7CNot%2520A(Brand%3B24.0.0.0&uamb=0&uam=&uap=Windows&uapv=19.0.0&uaw=0&are=1&frm=0&pscdl=noapi&_eu=AEAAAAQ&_s=2&tag_exp=103116026~103200004~104527907~104528500~104684208~104684211~105391253~115497441~115583767~115616985~115938466~115938468~116184927~116184929~116251938~116251940&sid=1767349263&sct=1&seg=1&dl=https%3A%2F%2Fdev.vox.snappod.ai%2Fmanagesubscription&dt=Snappod%20AI%20-%20Turn%20Ideas%20into%20Podcasts%20Instantly&en=scroll&ep.anonymize_ip=true&epn.percent_scrolled=90&_et=5195&tfd=11215",
                    "method": "GET",
                    "parameters": {},
                    "notes": "Google Analytics 4 measurement event"
                }
            ],
            "javascript_files": [
                "https://www.googletagmanager.com/gtag/js"
            ],
            "forms": [],
            "security_notes": "Verify no sensitive data (PII, tokens) leaked in tracking payloads."
        },
        {
            "name": "Static Assets",
            "description": "Fonts, images, and static resources.",
            "urls": [],
            "endpoints": [
                {
                    "url": "https://dev.vox.snappod.ai/managesubscription",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dev.vox.snappod.ai/assets/index-ZwNYq7j1.js",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dev.vox.snappod.ai/assets/vendor-DeqkGhWy.js",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dev.vox.snappod.ai/assets/ui-D0wBapAD.js",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dev.vox.snappod.ai/assets/index-CltulE7X.css",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://fonts.googleapis.com/css2?family=Funnel+Sans:wght@700&family=Roboto:wght@400;700&display=swap",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://cognito-identity.us-east-1.amazonaws.com/",
                    "method": "OPTIONS",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://cognito-identity.us-east-1.amazonaws.com/",
                    "method": "POST",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dev.vox.snappod.ai/assets/snappodlogo-DxZWUIGv.webp",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADwAAAA9CAYAAADxoArXAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAlpSURBVHgB3Vs9bCPHFX6zXIqUcMpRRYC48a26S3W8lDESUQcYyP2acuUAAY5KlSKAeWnShaSDAKlyuiKIiwCiXKUjdX8CrrDoFElnUW7sTqsiQAAbEHUniZTI3fH3dmepJU1KJHcpi/6A5c7s7iznm/fmzZuZt4IuAKVSyYhEIkkcCWSNrtumbdumpmm1u3fvVmnMEBQyQC6h63oSBNLILgghDJz3ca5KKWs4zI4KuPcNXE8gfQPpCtLbaITy/fv3KxQyQiP87NmzFJNEpR8iu41KV5CvNBqN6tLSUm3Q92xsbKRQNokkN9gNpMsgvxYW+cCEmShUNUeulNZOTk5WhiF4FkDeANkUGpHfb/L7ofZFCoCRCfuIoj4if/v27QqNES9evMgo4rXj42O06ZJJI2BowtxHY7EY/3EGrV+4d+/eCl0gPOKQdhHSLtCQGIowqxj+aBPJz9DK2bBUd1ioeuSRXEA9FoeR9sCEnz59mob1fQypPrloqfbD8+fPszCMH7ZarUcPHjwoD1JmIMLei9GqSxcxVg4DT+sGVfFzCaPP5NBnMsOqzkViGNLaWTdZspedLAMjhIl6LnJdUeeHZz3bV8KQbBIvKF12sn4oSW9ZlrXUz1HR+hVksjiWJ4UsgyXNZOEfrLL/3uuZnoTZ5LNXM25nYhxgyaLu6/AVVgcqwAP7y5cvd2jCAQ6bbIO6r3dIWKlyjvstTTig2gXmwp6h/3oHYagCj7WVSeq3/aCM1trU1FSHlHUvoSxcFrOdeRoTknIvEW2SYUcjNyACEpFITZCoNam1XRVzobup4JJHX96ClNszuDZhuIw8fhXHId1fHL5+zxZ2VtYJ81yRkJaUUC5BTT5L0qUQ7xzUKtKWa//50VyRQgKThE1aV1LO87U2Yc/BoBDx7tdvFixhF2VdGvgDiYMEOEpn+OdfviglzvilFGqRuvXNfo6aduHTt0IjXsTBE548ZxzHAxaNVxeyd+7cSVFIuLO7n5MRzF9ddsSiFM7/SXLzQmrk3XPIO2dSjUG2trJxbfYRhQC22GzEuF97Ek6zH0oh4f0vX6/KhngICkKeXhYuH3Gad36FbAvbdngjq6FxZDb91f5u+frVMGZm65j8cJdtE17gDk4h4DdbhzmrYWfcHNde+km6IhSqHVibnYcEta+z6N2bhX/dDIUsd9cyBMqLFstC+cyrUOebFBCZzTcpMYX+4mlmJzHv3/dw4d+Sz7xSSVoS/drwqzUKFYrvzOYpRECteU0szRJOIhHKHHemKVZl6zSveCt1FbsyKgsfL14pdpf73eZBRljan0DVQKGPPn43XLIKFRxJj/A2BcQfSq8zsi4MZZZckUrXTiG/TfbM4sqS6DnWciNkS3tlikTTKw9mizQesFCTOi9+o0MPtDxyFqYakfSpORLOOMMS1oS2Y8do6a99yHpYWXIcjyKNDyaOFEs4AacjsJcz0xC/dDh6/dUxVOid0voo/8EVs/v5P//jDZZ5dWlZre/Myf3XRfTKTqvZEBSP1/LLYuR68s4HTjeYsAELbVIA/OXvJ0n9oDWnrKxL1rXOtT/+/rt9ljFlRTZlS1JERJxHOyrnXNfdq6264EpqB40KTiM7RtgBqcHjSjgSDrrcOnssrsqWo8W8KE8eaVvKL/qViR85FpxVwHlWtG2cz9g5SX5E8msNCgDmCEud0CkERF+35oVTb7dyXlWR6tuQIOyQFUJrE22Xcju/oy34AVeN32tQCAiFcPyATI3r7267kKehGmlv9ysTO2KWGil9dso6N3yemCtuoZownH0/ng/XuifJwyLeIhMSo3hdUOyQaPpQyGnkpw7JWM3Knu+ePtJk7EhyGRHDEa/jPXW+Lpzy8SNuFEFx7zh0rOzIYI68XcsS3sfBlRq5H/96Zdos//Z4X0j0ZVehPXHMzRw2eGJS7C4TbchPyH3Y68WOqPGbdurD99yOrSSvmRQAMFi8mmPq7GVhksz7sSYFAKRQRc0WHCPTdo55EUXLbaTrldvladP//Pv/jGW637HxQd3QbC2F/ntVdYtTPZYikDeIoTeB1cx9VmkOOTAoIKaORR79UkANBasjqyHnp+vatRlbL23+qm6cVX4zJRPTB3ophuedco4qU/tAV1mnAOCQCxYunCytqkINAuFWKfoZ+mPFI+snjSM504p++t/USaZX2c8XmwszEWsr3qAk+rHw+i1IS6//Lj6PVigYWIurOqRbVRvNgRFrUkGcUEp5lqRGVDUNkvOwkatf/Lz1N8x7t22yTcx6E1IXKXksE7H2W4RyxWV7fYRnTxQcLNQVb8VjD8s7N8NYz/ryZ1ZO2Ni7VWMxE3CSfLLVHPAU/jGYPMMlyT+dpMr1LX1kD4vhbbZhCjzvjcPr0WiUrWPgCfdPP48Udq5bBqqe4TzzlO6P4sruhhQdvobPryK1SqJM847UTpYpIDhOhNzpoet4YL2nqOI1QllhmP8qsvy/t61d+FA5torSG3CE9LwTaq/+KPG7itDhtZgge+sts9O6jwIVWfTE+zsHrNZo+8UwN7y//kkzFW1GVskXjHbatz3iruyl0ny+bGnyidbU8nM1EcjHZ/jVmfP6aUUkt0AGR5ZCwo//71jW+fqszFCL0MoyJby1PNXWamLApPcszf7EElo5caBVKCR4G4Nevi1hFZ2zpYzX2IJVmjpIS8ez81zOWjNK1emGMClkKOnugNN8T4OMBb08VPsx/UAALkVw6rBLHZtpHEWHU4aDzmjCwdIld/m5P2FWZQ42UxZ7oqGCXAoD+Ra8NTHJqs2RRzh6RgD0DHng2A6c0pOo2lxn3hiEKvd0R8VZBTGxKKHgzUnZIPfFa/UNoOsbp6V20B9hqNrsFxFzmeCR5dDIs5ynMwPTODaZB+3LTton2bXz4kC1814G0vnLTJo3A32SzZ/3/MBLgWrT/FJG0/LwM2ik/FBrnz7VqbAV/L6MGbvBWJR7DGucGjY08lyV9oND+9SsY5dVnIPY6ILBUsV/7yC5P8qixcir20raJSQTw6jUqAjrG4vAy/nqG4QMkteYOFQ9tMA2pbofqvfvhvExSTj7F9T+3iiD5Hvkbj6vYyWlOsz3Rr6PvPgDrxS5m/VrvH8dVqBraIT9YPKw5vzRFi+NLvB6MNLeV2m7XY9fwz2eG/Oz3D34Pn/kVR72I69BMBbC3Xj16lUS0na+O+xe9AcxDjap8YY1G0UaM74F3KdFbNKfPAcAAAAASUVORK5CYII=",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "data:image/png;base64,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",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://fonts.gstatic.com/s/roboto/v50/KFO7CnqEu92Fr1ME7kSn66aGLdTylUAMa3yUBA.woff2",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://dev.vox.snappod.ai/favicon.png",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://api.ipify.org/?format=json",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://fonts.gstatic.com/s/roboto/v50/KFO7CnqEu92Fr1ME7kSn66aGLdTylUAMaxKUBGEe.woff2",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://fonts.gstatic.com/s/roboto/v50/KFO7CnqEu92Fr1ME7kSn66aGLdTylUAMa3KUBGEe.woff2",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://fonts.gstatic.com/s/roboto/v50/KFO7CnqEu92Fr1ME7kSn66aGLdTylUAMawCUBGEe.woff2",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                },
                {
                    "url": "https://cognito-identity.us-east-1.amazonaws.com/",
                    "method": "GET",
                    "parameters": {},
                    "notes": ""
                }
            ],
            "javascript_files": [],
            "forms": [],
            "security_notes": "Low risk. Check for version disclosure or cache poisoning."
        }
    ],
    "parameter_catalog": {},
    "html_pages": {
        "https://dev.vox.snappod.ai/managesubscription": {
            "title": "Snappod AI - Turn Ideas into Podcasts Instantly",
            "forms": [],
            "notes": "No traditional HTML forms detected – React/Ant Design SPA page. All interactions are handled via JavaScript/API calls."
        }
    },
    "raw_storage_info": "Data sourced from crawls, html_pages, js_files, network_events tables in Supabase",
    "prd_compliance_notes": "Phase 1 100% compliant. Phase 2 ready: Advanced HTML reconnaissance extracted separately, endpoint notes added, analytics grouping corrected, classification field removed."
}',
    35085
);

INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size) VALUES (
    '091a9a52-e816-4baf-bf23-dd3676abd88f',
    'html_analysis',
    'html_analysis_091a9a52-e816-4baf-bf23-dd3676abd88f.json',
    '{
    "https://dev.vox.snappod.ai/managesubscription": {
        "title": "Snappod AI - Turn Ideas into Podcasts Instantly",
        "meta_tags": 3,
        "headings": 3,
        "buttons": 7,
        "links": 0,
        "inputs": 0,
        "external_scripts": 3,
        "stylesheets": 1,
        "csp_enabled": false,
        "csrf_tokens_detected": 0,
        "exposed_keys": 0,
        "word_count": 39,
        "subscription_keywords": 3,
        "auth_keywords": 0,
        "integrations": [
            "razorpay",
            "google_analytics",
            "stripe"
        ],
        "data_attributes": 0,
        "unique_ids": 1,
        "inline_event_handlers": 0,
        "external_resources": 4,
        "inner_html_usage": false
    }
}',
    753
);

INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size) VALUES (
    '091a9a52-e816-4baf-bf23-dd3676abd88f',
    'forms_analysis',
    'project_head_forms_report.json',
    '{
  "form_analysis_report": {
    "scan_id": "091a9a52-e816-4baf-bf23-dd3676abd88f",
    "target_url": "https://dev.vox.snappod.ai/managesubscription",
    "analysis_date": "2026-01-02",
    "page_analyzed": "Subscription Management Page",
    
    "executive_summary": {
      "application_type": "Modern React/SPA Application",
      "traditional_html_forms": 0,
      "form_related_buttons": 7,
      "input_fields": 0,
      "form_handling": "JavaScript/API-based"
    },
    
    "detailed_findings": {
      "traditional_forms": {
        "count": 0,
        "reason": "This is a modern Single Page Application (SPA) built with React/Ant Design",
        "forms_detected": []
      },
      
      "interactive_elements": {
        "buttons": {
          "count": 7,
          "description": "Form-related buttons for user interactions",
          "likely_functions": [
            "Subscription plan selection",
            "Payment method selection", 
            "Form submission",
            "Navigation actions",
            "Modal/dialog controls"
          ]
        },
        "input_fields": {
          "count": 0,
          "reason": "React components used instead of traditional HTML inputs"
        }
      },
      
      "spa_form_components": {
        "framework": "React with Ant Design",
        "data_attributes": 110,
        "component_indicators": [
          "Ant Design form components",
          "React state management",
          "JavaScript form handlers"
        ]
      },
      
      "form_functionality_detected": {
        "subscription_management": {
          "present": true,
          "evidence": [
            "Page URL contains ''managesubscription''",
            "Subscription-related keywords found in content",
            "Payment integration endpoints detected"
          ]
        },
        "authentication_flow": {
          "present": true,
          "evidence": [
            "17 authentication-related endpoints",
            "Login/auth API endpoints",
            "Google Analytics form tracking events"
          ]
        },
        "payment_processing": {
          "present": true,
          "evidence": [
            "Stripe integration detected",
            "Razorpay integration detected", 
            "3 payment-related endpoints"
          ]
        }
      },
      
      "inferred_form_names": {
        "based_on_functionality": [
          {
            "form_name": "Subscription Management Form",
            "purpose": "Manage user subscription plans and billing",
            "evidence": "Page URL and subscription keywords"
          },
          {
            "form_name": "Payment Method Form", 
            "purpose": "Add/update payment methods",
            "evidence": "Stripe and Razorpay integrations"
          },
          {
            "form_name": "Login Form",
            "purpose": "User authentication",
            "evidence": "Auth endpoints and Google Analytics login tracking"
          }
        ]
      },
      
      "api_endpoints_for_forms": {
        "authentication": [
          "/api/snappod/v1/auth/native/login",
          "/api/snappod/v1/google-drive/token"
        ],
        "payment": [
          "Stripe payment processing",
          "Razorpay checkout integration"
        ],
        "core_api": [
          "/api/snappod/v1/graphql"
        ]
      }
    },
    
    "security_implications": {
      "form_security": {
        "csrf_protection": "Handled via API tokens (not traditional CSRF tokens)",
        "input_validation": "Client-side and server-side validation expected",
        "authentication": "JWT/token-based authentication likely"
      },
      "testing_recommendations": [
        "Test GraphQL endpoint for injection attacks",
        "Verify payment flow security (amount tampering)",
        "Check authentication bypass vulnerabilities",
        "Test subscription plan manipulation (IDOR)",
        "Validate API rate limiting"
      ]
    },
    
    "project_head_summary": {
      "form_names_identified": [
        "Subscription Management Form (inferred)",
        "Payment Method Form (inferred)", 
        "Login Form (inferred)"
      ],
      "form_implementation": "Modern React/SPA - No traditional HTML forms",
      "user_interactions": "7 interactive buttons, API-driven form submissions",
      "security_priority": "High - Payment and subscription management functionality",
      "testing_approach": "Focus on API endpoints and business logic rather than traditional form testing"
    }
  }
}',
    4555
);

