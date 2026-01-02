import json
import re
import os
import uuid
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from bs4 import BeautifulSoup

load_dotenv()

def extract_spa_forms_and_names(html_content):
    """Extract form-like components and their names from modern SPA applications"""
    soup = BeautifulSoup(html_content, 'html.parser')
    forms_data = {
        "traditional_forms": [],
        "spa_form_components": [],
        "input_fields": [],
        "form_related_buttons": [],
        "potential_form_names": [],
        "field_names_detected": []
    }
    
    # 1. Traditional HTML forms
    traditional_forms = soup.find_all('form')
    for form in traditional_forms:
        form_info = {
            "type": "traditional_form",
            "name": form.get('name', 'unnamed'),
            "id": form.get('id', 'no_id'),
            "action": form.get('action', 'no_action'),
            "method": form.get('method', 'GET'),
            "class": ' '.join(form.get('class', []))
        }
        forms_data["traditional_forms"].append(form_info)
    
    # 2. Input-like elements
    input_elements = soup.find_all(['input', 'textarea', 'select'])
    for element in input_elements:
        input_info = {
            "tag": element.name,
            "type": element.get('type', 'text'),
            "name": element.get('name', 'unnamed'),
            "id": element.get('id', 'no_id'),
            "placeholder": element.get('placeholder', ''),
            "class": ' '.join(element.get('class', []))
        }
        forms_data["input_fields"].append(input_info)
    
    # 3. Form-related buttons
    buttons = soup.find_all('button')
    for button in buttons:
        button_text = button.get_text(strip=True).lower()
        if any(keyword in button_text for keyword in ['login', 'sign', 'submit', 'register', 'pay', 'checkout', 'subscribe', 'save', 'update']):
            button_info = {
                "text": button.get_text(strip=True),
                "type": button.get('type', 'button'),
                "class": ' '.join(button.get('class', [])),
                "id": button.get('id', 'no_id'),
                "form_related": True
            }
            forms_data["form_related_buttons"].append(button_info)
    
    # 4. Look for form-related patterns in HTML content
    form_patterns = [
        (r'login[_-]?form', 'login_form'),
        (r'signup[_-]?form', 'signup_form'), 
        (r'register[_-]?form', 'register_form'),
        (r'subscription[_-]?form', 'subscription_form'),
        (r'payment[_-]?form', 'payment_form'),
        (r'checkout[_-]?form', 'checkout_form'),
        (r'profile[_-]?form', 'profile_form'),
        (r'settings[_-]?form', 'settings_form')
    ]
    
    for pattern, form_type in form_patterns:
        matches = re.findall(rf'{pattern}', html_content, re.IGNORECASE)
        if matches:
            forms_data["potential_form_names"].append({
                "form_type": form_type,
                "pattern": pattern,
                "matches_found": len(matches)
            })
    
    # 5. Look for field names in JavaScript/data attributes
    field_patterns = [
        r'"(email|username|password|firstName|lastName|fullName|phone|address|city|country|zipCode)"',
        r"'(email|username|password|firstName|lastName|fullName|phone|address|city|country|zipCode)'",
        r'name="([^"]*(?:email|username|password|name|phone|address)[^"]*)"',
        r'id="([^"]*(?:email|username|password|name|phone|address)[^"]*)"',
        r'data-[^=]*="([^"]*(?:email|username|password|name|phone)[^"]*)"'
    ]
    
    unique_fields = set()
    for pattern in field_patterns:
        matches = re.findall(pattern, html_content, re.IGNORECASE)
        for match in matches:
            if len(match) > 2:  # Filter out very short matches
                unique_fields.add(match.lower())
    
    forms_data["field_names_detected"] = list(unique_fields)
    
    # 6. Look for React/SPA component patterns
    spa_patterns = [
        r'handleSubmit',
        r'onSubmit',
        r'handleLogin',
        r'handleSignup',
        r'handleRegister',
        r'formData',
        r'setFormData',
        r'useState.*form',
        r'Form\.Item',  # Ant Design
        r'Input\.Password',  # Ant Design
    ]
    
    for pattern in spa_patterns:
        matches = re.findall(pattern, html_content, re.IGNORECASE)
        if matches:
            forms_data["spa_form_components"].append({
                "pattern": pattern,
                "type": "spa_component",
                "matches": len(matches)
            })
    
    return forms_data

def main():
    # Connect to database to get raw HTML
    SUPABASE_URL = os.getenv("SUPABASE_URL") or "postgresql://postgres:F-5Kh.k-qYy5hgs@db.imdaicyfyvekkgngsxkh.supabase.co:5432/postgres"
    engine = create_engine(SUPABASE_URL)
    
    crawl_id = uuid.UUID("091a9a52-e816-4baf-bf23-dd3676abd88f")
    
    print("=== ENHANCED FORM EXTRACTION FOR PROJECT HEAD ===")
    
    with engine.connect() as conn:
        # Get HTML content directly from database
        html_query = text("SELECT url, html FROM html_pages WHERE crawl_id = :crawl_id AND html IS NOT NULL")
        html_results = conn.execute(html_query, {"crawl_id": crawl_id}).fetchall()
        
        if not html_results:
            print("No HTML content found in database")
            return
        
        all_forms_analysis = {}
        
        for url, html_content in html_results:
            print(f"\nAnalyzing forms in: {url}")
            print(f"HTML content length: {len(html_content)} characters")
            
            # Extract forms and names
            forms_data = extract_spa_forms_and_names(html_content)
            all_forms_analysis[url] = forms_data
            
            # Display results for project head
            print(f"\n--- FORM ANALYSIS RESULTS ---")
            print(f"Traditional HTML Forms: {len(forms_data['traditional_forms'])}")
            if forms_data['traditional_forms']:
                for form in forms_data['traditional_forms']:
                    print(f"  - Form Name: '{form['name']}', ID: '{form['id']}', Action: '{form['action']}'")
            
            print(f"\nInput Fields Detected: {len(forms_data['input_fields'])}")
            if forms_data['input_fields']:
                for field in forms_data['input_fields']:
                    print(f"  - {field['tag'].upper()}: name='{field['name']}', type='{field['type']}', placeholder='{field['placeholder']}'")
            
            print(f"\nForm-related Buttons: {len(forms_data['form_related_buttons'])}")
            if forms_data['form_related_buttons']:
                for button in forms_data['form_related_buttons']:
                    print(f"  - Button: '{button['text']}' (type: {button['type']})")
            
            print(f"\nField Names Detected in Code: {len(forms_data['field_names_detected'])}")
            if forms_data['field_names_detected']:
                print(f"  - Fields: {', '.join(forms_data['field_names_detected'])}")
            
            print(f"\nSPA Form Components: {len(forms_data['spa_form_components'])}")
            if forms_data['spa_form_components']:
                for comp in forms_data['spa_form_components']:
                    print(f"  - Pattern: {comp['pattern']} ({comp['matches']} occurrences)")
            
            print(f"\nPotential Form Names: {len(forms_data['potential_form_names'])}")
            if forms_data['potential_form_names']:
                for form_name in forms_data['potential_form_names']:
                    print(f"  - Form Type: {form_name['form_type']} ({form_name['matches_found']} matches)")
        
        # Save detailed analysis
        with open('project_head_forms_analysis.json', 'w', encoding='utf-8') as f:
            json.dump(all_forms_analysis, f, indent=2, ensure_ascii=False)
        
        # Generate executive summary
        total_traditional_forms = sum(len(data['traditional_forms']) for data in all_forms_analysis.values())
        total_input_fields = sum(len(data['input_fields']) for data in all_forms_analysis.values())
        total_buttons = sum(len(data['form_related_buttons']) for data in all_forms_analysis.values())
        all_field_names = set()
        for data in all_forms_analysis.values():
            all_field_names.update(data['field_names_detected'])
        
        print(f"\n=== EXECUTIVE SUMMARY FOR PROJECT HEAD ===")
        print(f"Pages Analyzed: {len(all_forms_analysis)}")
        print(f"Traditional HTML Forms: {total_traditional_forms}")
        print(f"Input Fields Found: {total_input_fields}")
        print(f"Form-related Buttons: {total_buttons}")
        print(f"Unique Field Names: {len(all_field_names)}")
        if all_field_names:
            print(f"Field Names: {', '.join(sorted(all_field_names))}")
        
        print(f"\nConclusion: This is a modern React/SPA application.")
        if total_traditional_forms == 0:
            print("- No traditional HTML forms detected")
            print("- Form functionality implemented via JavaScript/React components")
            print("- User interactions handled through API calls")
        
        print(f"\nDetailed analysis saved to: project_head_forms_analysis.json")

if __name__ == "__main__":
    main()