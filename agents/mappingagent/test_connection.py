import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

# Test connection
SUPABASE_URL = os.getenv("SUPABASE_URL")
print(f"Testing connection to: {SUPABASE_URL}")

try:
    engine = create_engine(SUPABASE_URL)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("✅ Connection successful!")
except Exception as e:
    print(f"❌ Connection failed: {e}")
    print("\nPlease verify:")
    print("1. Your Supabase project is active")
    print("2. The database URL is correct")
    print("3. Your internet connection is working")