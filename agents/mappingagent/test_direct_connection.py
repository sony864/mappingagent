import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def test_direct_connection():
    # Parse the URL manually
    url = os.getenv("SUPABASE_URL")
    print(f"Testing direct connection to: {url}")
    
    # Extract connection parameters
    # postgresql://postgres:F-5Kh.k-qYy5hgs@db.imdaicyfyvekkgngsxkh.supabase.co:5432/postgres
    
    try:
        conn = psycopg2.connect(
            host="db.imdaicyfyvekkgngsxkh.supabase.co",
            port=5432,
            database="postgres",
            user="postgres",
            password="F-5Kh.k-qYy5hgs"
        )
        
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        
        print("Database connection successful!")
        print(f"Test query result: {result}")
        
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False

if __name__ == "__main__":
    test_direct_connection()