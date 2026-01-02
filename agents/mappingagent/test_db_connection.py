import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

def test_database_connection():
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    print(f"Testing connection to: {SUPABASE_URL}")
    
    try:
        engine = create_engine(SUPABASE_URL)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1 as test"))
            print("✅ Database connection successful!")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

if __name__ == "__main__":
    test_database_connection()