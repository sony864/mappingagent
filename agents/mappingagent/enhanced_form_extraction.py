import json
import re
from bs4 import BeautifulSoup

def extract_spa_forms_and_names(html_content):
    """Extract form-like components and their names from modern SPA applications"""
    soup = BeautifulSoup(html_content, 'html.parser')
    forms_data = {
        "traditional_forms": [],
        "spa_form_components": [],
        "input_fields": [],
        "form_related_elements": [],
        "potential_form_names": []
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
            "class": form.get('class', [])
        }
        forms_data["traditional_forms"].append(form_info)
    
    # 2. React/SPA form components (look for common patterns)
    # Search for form-related class names and data attributes
    form_patterns = [
        r'login[_-]?form',
        r'signup[_-]?form', 
        r'register[_-]?form',
        r'subscription[_-]?form',
        r'payment[_-]?form',
        r'checkout[_-]?form',
        r'contact[_-]?form',
        r'profile[_-]?form',
        r'settings[_-]?form'
    ]
    
    # Look in class names
    for pattern in form_patterns:
        matches = re.findall(rf'class="[^"]*{pattern}[^"]*"', html_content, re.IGNORECASE)
        for match in matches:
            forms_data["potential_form_names"].append({
                "pattern": pattern,
                "found_in": "class_attribute",
                "full_match": match
            })
    
    # Look in data attributes
    for pattern in form_patterns:
        matches = re.findall(rf'data-[^=]*{pattern}[^=]*="[^"]*"', html_content, re.IGNORECASE)
        for match in matches:
            forms_data["potential_form_names"].append({
                "pattern": pattern,
                "found_in": "data_attribute", 
                "full_match": match
            })
    
    # 3. Input-like elements (even if not in forms)
    input_elements = soup.find_all(['input', 'textarea', 'select'])
    for element in input_elements:
        input_info = {
            "tag": element.name,
            "type": element.get('type', 'text'),
            "name": element.get('name', 'unnamed'),
            "id": element.get('id', 'no_id'),
            "placeholder": element.get('placeholder', ''),
            "class": element.get('class', [])
        }
        forms_data["input_fields"].append(input_info)
    
    # 4. Button elements that might be form-related
    buttons = soup.find_all('button')
    for button in buttons:
        button_text = button.get_text(strip=True).lower()
        if any(keyword in button_text for keyword in ['login', 'sign', 'submit', 'register', 'pay', 'checkout', 'subscribe']):
            button_info = {
                "text": button.get_text(strip=True),
                "type": button.get('type', 'button'),
                "class": button.get('class', []),
                "id": button.get('id', 'no_id'),
                "onclick": button.get('onclick', ''),
                "form_related": True
            }
            forms_data["form_related_elements"].append(button_info)
    
    # 5. Look for React component names in the HTML
    react_form_patterns = [
        r'<[A-Z][a-zA-Z]*Form[^>]*>',  # Components ending with 'Form'
        r'<[A-Z][a-zA-Z]*Login[^>]*>', # Login components
        r'<[A-Z][a-zA-Z]*Signup[^>]*>', # Signup components
        r'<[A-Z][a-zA-Z]*Register[^>]*>', # Register components
    ]
    
    for pattern in react_form_patterns:
        matches = re.findall(pattern, html_content)
        for match in matches:
            forms_data["spa_form_components"].append({
                "component": match,
                "type": "react_component"
            })
    
    # 6. Look for form-related JavaScript function names
    js_form_functions = re.findall(r'(handle[A-Z][a-zA-Z]*(?:Submit|Login|Signup|Register|Form))', html_content)
    for func in js_form_functions:
        forms_data["spa_form_components"].append({
            "function": func,
            "type": "javascript_handler"
        })
    
    # 7. Look for form field names in JavaScript/React
    field_patterns = [
        r'"(email|username|password|firstName|lastName|phone|address)"',
        r"'(email|username|password|firstName|lastName|phone|address)'",
        r'name="([^"]*(?:email|username|password|name|phone|address)[^"]*)"'
    ]
    
    for pattern in field_patterns:
        matches = re.findall(pattern, html_content, re.IGNORECASE)
        for match in matches:
            forms_data["input_fields"].append({
                "field_name": match,
                "found_in": "javascript_code",
                "type": "inferred_field"
            })
    
    return forms_data

def main():
    # Load sitemap
    with open('sitemap.json', 'r', encoding='utf-8') as f:
        sitemap = json.load(f)
    
    print("=== ENHANCED FORM EXTRACTION ===")
    
    # Extract HTML pages
    html_pages = sitemap.get('html_pages', {})
    
    if not html_pages:
        print("No HTML pages found in sitemap")
        return
    
    # Analyze each HTML page for forms
    all_forms_analysis = {}
    
    for url, page_data in html_pages.items():
        print(f"\nAnalyzing forms in: {url}")
        
        raw_html = page_data.get('raw_html', '')
        if not raw_html:
            print("  No raw HTML content found")
            continue
        
        # Extract forms and names
        forms_data = extract_spa_forms_and_names(raw_html)
        all_forms_analysis[url] = forms_data
        
        # Display results
        print(f"  Traditional Forms: {len(forms_data['traditional_forms'])}")
        for form in forms_data['traditional_forms']:
            print(f"    - Name: {form['name']}, ID: {form['id']}, Action: {form['action']}")
        
        print(f"  SPA Form Components: {len(forms_data['spa_form_components'])}")
        for comp in forms_data['spa_form_components']:
            if 'component' in comp:
                print(f"    - React Component: {comp['component']}")
            elif 'function' in comp:
                print(f"    - JS Handler: {comp['function']}")
        
        print(f"  Input Fields: {len(forms_data['input_fields'])}")
        unique_fields = set()
        for field in forms_data['input_fields']:
            if 'field_name' in field:
                unique_fields.add(field['field_name'])
            elif field.get('name') != 'unnamed':
                unique_fields.add(field['name'])
        
        for field in unique_fields:
            print(f"    - Field: {field}")
        
        print(f"  Form-related Buttons: {len(forms_data['form_related_elements'])}")
        for button in forms_data['form_related_elements']:
            print(f"    - Button: '{button['text']}' (type: {button['type']})")
        
        print(f"  Potential Form Names: {len(forms_data['potential_form_names'])}")
        for form_name in forms_data['potential_form_names']:
            print(f"    - Pattern: {form_name['pattern']} in {form_name['found_in']}")
    
    # Save enhanced forms analysis
    with open('enhanced_forms_analysis.json', 'w', encoding='utf-8') as f:
        json.dump(all_forms_analysis, f, indent=2, ensure_ascii=False)
    
    print(f"\nEnhanced forms analysis saved to enhanced_forms_analysis.json")
    
    # Generate summary for project head
    summary = {
        "total_pages_analyzed": len(all_forms_analysis),
        "pages_with_traditional_forms": sum(1 for data in all_forms_analysis.values() if data['traditional_forms']),
        "pages_with_spa_components": sum(1 for data in all_forms_analysis.values() if data['spa_form_components']),
        "total_form_related_buttons": sum(len(data['form_related_elements']) for data in all_forms_analysis.values()),
        "unique_field_names": list(set(
            field.get('field_name', field.get('name', ''))
            for data in all_forms_analysis.values()
            for field in data['input_fields']
            if field.get('field_name') or (field.get('name') and field.get('name') != 'unnamed')
        )),
        "form_patterns_detected": list(set(
            form_name['pattern']
            for data in all_forms_analysis.values()
            for form_name in data['potential_form_names']
        ))
    }
    
    print(f"\n=== SUMMARY FOR PROJECT HEAD ===")
    print(f"Pages analyzed: {summary['total_pages_analyzed']}")
    print(f"Traditional HTML forms: {summary['pages_with_traditional_forms']}")
    print(f"SPA form components: {summary['pages_with_spa_components']}")
    print(f"Form-related buttons: {summary['total_form_related_buttons']}")
    print(f"Unique field names found: {', '.join(summary['unique_field_names']) if summary['unique_field_names'] else 'None detected'}")
    print(f"Form patterns detected: {', '.join(summary['form_patterns_detected']) if summary['form_patterns_detected'] else 'None detected'}")

if __name__ == "__main__":
    main()