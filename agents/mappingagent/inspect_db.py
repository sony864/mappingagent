import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
engine = create_engine(SUPABASE_URL)

with engine.connect() as conn:
    # Check what tables exist
    tables_result = conn.execute(text("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
    """))
    
    print("Available tables:")
    tables = []
    for row in tables_result:
        table_name = row[0]
        tables.append(table_name)
        print(f"  - {table_name}")
    
    # Check columns in crawls table if it exists
    if 'crawls' in tables:
        print("\nColumns in 'crawls' table:")
        columns_result = conn.execute(text("""
            SELECT column_name, data_type 
            FROM information_schema.columns 
            WHERE table_name = 'crawls' AND table_schema = 'public'
        """))
        
        for row in columns_result:
            print(f"  - {row[0]} ({row[1]})")
    
    # Check if there are any crawl records
    if 'crawls' in tables:
        count_result = conn.execute(text("SELECT COUNT(*) FROM crawls"))
        count = count_result.fetchone()[0]
        print(f"\nTotal crawl records: {count}")
        
        if count > 0:
            sample_result = conn.execute(text("SELECT * FROM crawls LIMIT 1"))
            print("\nSample record:")
            for row in sample_result:
                print(f"  {dict(row._mapping)}")