import json

with open('sitemap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

html_content = data['html_pages']['https://dev.vox.snappod.ai/managesubscription']['raw_html']

print('Searching for forms in HTML:')
print(f'<form tags found: {html_content.count("<form")}')
print(f'<input tags found: {html_content.count("<input")}')
print(f'<button tags found: {html_content.count("<button")}')
print(f'<textarea tags found: {html_content.count("<textarea")}')
print(f'<select tags found: {html_content.count("<select")}')

# Look for form-like patterns
print(f'\nForm-related patterns:')
print(f'type="email" found: {html_content.count("type=\"email\"")}')
print(f'type="password" found: {html_content.count("type=\"password\"")}')
print(f'type="submit" found: {html_content.count("type=\"submit\"")}')

# Show a snippet with input elements
if '<input' in html_content:
    start = html_content.find('<input')
    end = html_content.find('>', start) + 1
    print(f'\nFirst input element: {html_content[start:end]}')