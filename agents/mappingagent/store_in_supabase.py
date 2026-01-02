import os
import json
import uuid
from datetime import datetime
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

def store_outputs_in_supabase():
    """Store sitemap and HTML analysis outputs in Supabase database"""
    
    # Database connection
    SUPABASE_URL = os.getenv("SUPABASE_URL") or "postgresql://postgres:F-5Kh.k-qYy5hgs@db.imdaicyfyvekkgngsxkh.supabase.co:5432/postgres"
    engine = create_engine(SUPABASE_URL)
    
    crawl_id = uuid.UUID("091a9a52-e816-4baf-bf23-dd3676abd88f")
    
    print("=== STORING OUTPUTS IN SUPABASE ===")
    
    try:
        with engine.connect() as conn:
            # Create table for storing analysis outputs if it doesn't exist
            create_table_query = text("""
                CREATE TABLE IF NOT EXISTS analysis_outputs (
                    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
                    crawl_id UUID NOT NULL,
                    output_type VARCHAR(50) NOT NULL,
                    filename VARCHAR(255) NOT NULL,
                    content TEXT NOT NULL,
                    file_size INTEGER,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                )
            """)
            conn.execute(create_table_query)
            conn.commit()
            print("✓ Analysis outputs table ready")
            
            # 1. Store sitemap.json
            try:
                with open('sitemap.json', 'r', encoding='utf-8') as f:
                    sitemap_content = f.read()
                
                sitemap_query = text("""
                    INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size)
                    VALUES (:crawl_id, :output_type, :filename, :content, :file_size)
                """)
                
                conn.execute(sitemap_query, {
                    "crawl_id": crawl_id,
                    "output_type": "sitemap",
                    "filename": "sitemap.json",
                    "content": sitemap_content,
                    "file_size": len(sitemap_content)
                })
                conn.commit()
                print(f"✓ Sitemap stored ({len(sitemap_content)} characters)")
                
            except FileNotFoundError:
                print("✗ sitemap.json not found")
            
            # 2. Store HTML analysis
            html_analysis_file = f"html_analysis_{crawl_id}.json"
            try:
                with open(html_analysis_file, 'r', encoding='utf-8') as f:
                    html_analysis_content = f.read()
                
                html_analysis_query = text("""
                    INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size)
                    VALUES (:crawl_id, :output_type, :filename, :content, :file_size)
                """)
                
                conn.execute(html_analysis_query, {
                    "crawl_id": crawl_id,
                    "output_type": "html_analysis",
                    "filename": html_analysis_file,
                    "content": html_analysis_content,
                    "file_size": len(html_analysis_content)
                })
                conn.commit()
                print(f"✓ HTML analysis stored ({len(html_analysis_content)} characters)")
                
            except FileNotFoundError:
                print(f"✗ {html_analysis_file} not found")
            
            # 3. Store forms analysis report
            try:
                with open('project_head_forms_report.json', 'r', encoding='utf-8') as f:
                    forms_report_content = f.read()
                
                forms_report_query = text("""
                    INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size)
                    VALUES (:crawl_id, :output_type, :filename, :content, :file_size)
                """)
                
                conn.execute(forms_report_query, {
                    "crawl_id": crawl_id,
                    "output_type": "forms_analysis",
                    "filename": "project_head_forms_report.json",
                    "content": forms_report_content,
                    "file_size": len(forms_report_content)
                })
                conn.commit()
                print(f"✓ Forms analysis stored ({len(forms_report_content)} characters)")
                
            except FileNotFoundError:
                print("✗ project_head_forms_report.json not found")
            
            # 4. Verify storage
            verify_query = text("""
                SELECT output_type, filename, file_size, created_at 
                FROM analysis_outputs 
                WHERE crawl_id = :crawl_id 
                ORDER BY created_at DESC
            """)
            
            results = conn.execute(verify_query, {"crawl_id": crawl_id}).fetchall()
            
            print(f"\n=== VERIFICATION ===")
            print(f"Files stored in Supabase: {len(results)}")
            for row in results:
                output_type, filename, file_size, created_at = row
                print(f"- {output_type}: {filename} ({file_size} chars) at {created_at}")
            
            # 5. Generate summary
            summary = {
                "crawl_id": str(crawl_id),
                "storage_timestamp": datetime.utcnow().isoformat(),
                "files_stored": len(results),
                "total_size": sum(row[2] for row in results),
                "storage_location": "Supabase analysis_outputs table"
            }
            
            # Store summary as well
            summary_query = text("""
                INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size)
                VALUES (:crawl_id, :output_type, :filename, :content, :file_size)
            """)
            
            conn.execute(summary_query, {
                "crawl_id": crawl_id,
                "output_type": "storage_summary",
                "filename": "storage_summary.json",
                "content": json.dumps(summary, indent=2),
                "file_size": len(json.dumps(summary))
            })
            conn.commit()
            
            print(f"\n=== STORAGE COMPLETE ===")
            print(f"Total files stored: {len(results) + 1}")
            print(f"Total size: {summary['total_size']} characters")
            print(f"Storage location: Supabase database -> analysis_outputs table")
            print(f"Crawl ID: {crawl_id}")
            
    except Exception as e:
        print(f"Error storing outputs: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = store_outputs_in_supabase()
    if success:
        print("\nAll outputs successfully stored in Supabase!")
    else:
        print("\nFailed to store outputs in Supabase")