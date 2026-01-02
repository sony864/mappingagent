import os
import uuid
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
engine = create_engine(SUPABASE_URL)

crawl_id = uuid.UUID("091a9a52-e816-4baf-bf23-dd3676abd88f")

with engine.connect() as conn:
    # Count network events
    result = conn.execute(text("SELECT COUNT(*) FROM network_events WHERE crawl_id = :crawl_id"), {"crawl_id": crawl_id})
    count = result.fetchone()[0]
    print(f"Network events count: {count}")
    
    # Sample network event
    if count > 0:
        result = conn.execute(text("SELECT data FROM network_events WHERE crawl_id = :crawl_id LIMIT 1"), {"crawl_id": crawl_id})
        sample = result.fetchone()[0]
        print(f"Sample network event URL: {sample.get('url', 'No URL found')}")
        print(f"Sample network event method: {sample.get('method', 'No method found')}")