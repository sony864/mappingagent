import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
engine = create_engine(SUPABASE_URL)

with engine.connect() as conn:
    # Check columns in html_pages table
    result = conn.execute(text("SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'html_pages' AND table_schema = 'public'"))
    
    print("Columns in html_pages table:")
    for row in result:
        print(f"  - {row[0]} ({row[1]})")
    
    # Check sample data
    sample_result = conn.execute(text("SELECT * FROM html_pages LIMIT 1"))
    sample = sample_result.fetchone()
    if sample:
        print(f"\nSample record keys: {list(sample._mapping.keys())}")