import json
import os
from datetime import datetime

def create_local_storage_solution():
    """Create a local storage solution for Supabase upload"""
    
    crawl_id = "091a9a52-e816-4baf-bf23-dd3676abd88f"
    
    # Create storage directory
    storage_dir = "supabase_ready_files"
    os.makedirs(storage_dir, exist_ok=True)
    
    print("=== CREATING LOCAL STORAGE SOLUTION ===")
    
    files_to_process = [
        ("sitemap", "sitemap.json"),
        ("html_analysis", f"html_analysis_{crawl_id}.json"),
        ("forms_analysis", "project_head_forms_report.json")
    ]
    
    storage_records = []
    
    for output_type, filename in files_to_process:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Create storage record
            record = {
                "crawl_id": crawl_id,
                "output_type": output_type,
                "filename": filename,
                "content": content,
                "file_size": len(content),
                "created_at": datetime.utcnow().isoformat() + "Z"
            }
            
            storage_records.append(record)
            
            # Save individual file for easy access
            output_file = os.path.join(storage_dir, f"{output_type}_{crawl_id}.json")
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(record, f, indent=2, ensure_ascii=False)
            
            print(f"SUCCESS {output_type}: {len(content):,} characters -> {output_file}")
            
        except FileNotFoundError:
            print(f"ERROR {filename} not found")
    
    # Create combined storage file
    combined_file = os.path.join(storage_dir, f"all_outputs_{crawl_id}.json")
    with open(combined_file, 'w', encoding='utf-8') as f:
        json.dump({
            "storage_metadata": {
                "crawl_id": crawl_id,
                "total_files": len(storage_records),
                "total_size": sum(r["file_size"] for r in storage_records),
                "created_at": datetime.utcnow().isoformat() + "Z",
                "ready_for_supabase": True
            },
            "records": storage_records
        }, f, indent=2, ensure_ascii=False)
    
    # Create SQL script for manual execution
    sql_script = os.path.join(storage_dir, "supabase_insert_script.sql")
    with open(sql_script, 'w', encoding='utf-8') as f:
        f.write("-- Supabase Insert Script\n")
        f.write("-- Execute this in Supabase SQL Editor\n\n")
        
        f.write("CREATE TABLE IF NOT EXISTS analysis_outputs (\n")
        f.write("    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),\n")
        f.write("    crawl_id UUID NOT NULL,\n")
        f.write("    output_type VARCHAR(50) NOT NULL,\n")
        f.write("    filename VARCHAR(255) NOT NULL,\n")
        f.write("    content TEXT NOT NULL,\n")
        f.write("    file_size INTEGER,\n")
        f.write("    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()\n")
        f.write(");\n\n")
        
        for record in storage_records:
            content_escaped = record["content"].replace("'", "''")
            f.write(f"INSERT INTO analysis_outputs (crawl_id, output_type, filename, content, file_size) VALUES (\n")
            f.write(f"    '{record['crawl_id']}',\n")
            f.write(f"    '{record['output_type']}',\n")
            f.write(f"    '{record['filename']}',\n")
            f.write(f"    '{content_escaped}',\n")
            f.write(f"    {record['file_size']}\n")
            f.write(f");\n\n")
    
    print(f"\n=== LOCAL STORAGE COMPLETE ===")
    print(f"Directory: {storage_dir}/")
    print(f"Files created: {len(storage_records) + 2}")
    print(f"Combined file: {combined_file}")
    print(f"SQL script: {sql_script}")
    print(f"\n=== MANUAL UPLOAD OPTIONS ===")
    print("1. Use the SQL script in Supabase SQL Editor")
    print("2. Upload individual JSON files via Supabase dashboard")
    print("3. Use the combined JSON file for bulk processing")
    
    return storage_dir

if __name__ == "__main__":
    storage_dir = create_local_storage_solution()
    print(f"\nSUCCESS Local storage solution created in: {storage_dir}/")
    print("Ready for manual Supabase upload when database connection is available.")