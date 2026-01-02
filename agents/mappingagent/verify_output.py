import os
import uuid
import json
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
engine = create_engine(SUPABASE_URL)

crawl_id = uuid.UUID("091a9a52-e816-4baf-bf23-dd3676abd88f")

with engine.connect() as conn:
    print("=== DATABASE VERIFICATION ===")
    
    # 1. Check crawl info
    crawl_result = conn.execute(text("SELECT target_url, created_at, status FROM crawls WHERE id = :crawl_id"), {"crawl_id": crawl_id})
    crawl_data = crawl_result.fetchone()
    print(f"Crawl target: {crawl_data[0]}")
    print(f"Crawl status: {crawl_data[2]}")
    print(f"Crawl date: {crawl_data[1]}")
    
    # 2. Check html_pages
    urls_result = conn.execute(text("SELECT DISTINCT url FROM html_pages WHERE crawl_id = :crawl_id AND url IS NOT NULL"), {"crawl_id": crawl_id})
    urls = [row[0] for row in urls_result.fetchall()]
    print(f"\nHTML Pages URLs: {len(urls)}")
    for url in urls:
        print(f"  - {url}")
    
    # 3. Check js_files
    js_result = conn.execute(text("SELECT url FROM js_files WHERE crawl_id = :crawl_id AND url IS NOT NULL"), {"crawl_id": crawl_id})
    js_files = [row[0] for row in js_result.fetchall()]
    print(f"\nJS Files: {len(js_files)}")
    for js in js_files:
        print(f"  - {js}")
    
    # 4. Check network_events
    network_result = conn.execute(text("SELECT COUNT(*) FROM network_events WHERE crawl_id = :crawl_id"), {"crawl_id": crawl_id})
    network_count = network_result.fetchone()[0]
    print(f"\nNetwork Events: {network_count}")
    
    # 5. Get unique endpoints from network_events
    endpoints_result = conn.execute(text("SELECT data FROM network_events WHERE crawl_id = :crawl_id"), {"crawl_id": crawl_id})
    unique_endpoints = {}
    for (data,) in endpoints_result.fetchall():
        if data and 'url' in data:
            url = data['url']
            method = data.get('method', 'GET').upper()
            key = f"{method} {url}"
            if key not in unique_endpoints:
                unique_endpoints[key] = {"url": url, "method": method}
    
    print(f"\nUnique Endpoints from Network Events: {len(unique_endpoints)}")
    
    print("\n=== SITEMAP VERIFICATION ===")
    
    # Load sitemap
    with open("sitemap.json", "r") as f:
        sitemap = json.load(f)
    
    print(f"Sitemap scan_id: {sitemap['scan_id']}")
    print(f"Sitemap target: {sitemap['target']}")
    print(f"Sitemap status: {sitemap['status']}")
    print(f"Sitemap total_urls: {sitemap['statistics']['total_urls']}")
    print(f"Sitemap total_js_files: {sitemap['statistics']['total_js_files']}")
    print(f"Sitemap total_endpoints: {sitemap['statistics']['total_endpoints']}")
    
    # Count endpoints in sitemap
    sitemap_endpoints = 0
    for feature in sitemap['features']:
        sitemap_endpoints += len(feature['endpoints'])
    
    print(f"\nActual endpoints in sitemap: {sitemap_endpoints}")
    
    print("\n=== COMPARISON ===")
    print(f"URLs - DB: {len(urls)}, Sitemap: {sitemap['statistics']['total_urls']} ✓" if len(urls) == sitemap['statistics']['total_urls'] else f"URLs - DB: {len(urls)}, Sitemap: {sitemap['statistics']['total_urls']} ✗")
    print(f"JS Files - DB: {len(js_files)}, Sitemap: {sitemap['statistics']['total_js_files']} ✓" if len(js_files) == sitemap['statistics']['total_js_files'] else f"JS Files - DB: {len(js_files)}, Sitemap: {sitemap['statistics']['total_js_files']} ✗")
    print(f"Endpoints - DB: {len(unique_endpoints)}, Sitemap: {sitemap_endpoints} ✓" if len(unique_endpoints) == sitemap_endpoints else f"Endpoints - DB: {len(unique_endpoints)}, Sitemap: {sitemap_endpoints} ✗")