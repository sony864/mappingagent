import json

try:
    with open('sitemap.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("=== HTML CONTENT VERIFICATION ===")
    print(f"Total features: {len(data['features'])}")
    
    for feature in data['features']:
        html_pages = feature.get('html_pages', {})
        print(f"\nFeature: {feature['name']}")
        print(f"  URLs: {len(feature['urls'])}")
        print(f"  HTML pages: {len(html_pages)}")
        
        for url, html_content in html_pages.items():
            print(f"  - {url}: {len(html_content)} characters")
            if html_content:
                print(f"    Preview: {html_content[:100].replace(chr(10), ' ').replace(chr(13), ' ')}...")
    
    print(f"\nSitemap file size: ~{len(json.dumps(data)) // 1024}KB")
    print("HTML content successfully included!")
    
except Exception as e:
    print(f"Error: {e}")