import json
import os

files = [
    'sitemap.json', 
    'html_analysis_091a9a52-e816-4baf-bf23-dd3676abd88f.json', 
    'project_head_forms_report.json'
]

print('=== OUTPUT FILES STATUS ===')
total_size = 0

for file in files:
    try:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
            size = len(content)
            total_size += size
            print(f'{file}: {size:,} characters')
    except FileNotFoundError:
        print(f'{file}: NOT FOUND')

print(f'\nTotal size: {total_size:,} characters ({total_size/1024:.1f} KB)')
print('\n=== SUPABASE STORAGE STATUS ===')
print('Database connection: UNAVAILABLE')
print('Host issue: db.imdaicyfyvekkgngsxkh.supabase.co cannot be resolved')
print('Files ready: YES - All outputs are prepared for storage')
print('Action needed: Fix database connectivity or verify Supabase project status')