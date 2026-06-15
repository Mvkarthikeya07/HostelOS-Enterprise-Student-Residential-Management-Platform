import os
import re

for filename in ['complaints.html', 'portal_warden.html']:
    path = os.path.join(r'c:\Users\Hp\Desktop\HostelFoodSystem - Copy\templates', filename)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The regex might have caused actual literal newlines inside the replace() call.
    # We want to replace it with: replace(/(\\r\\n|\\n|\\r)/gm, ' ')
    
    # We can use regex to find: replace(/( ... )/gm
    # Because of literal newlines, we look for `replace(/( ` followed by anything up to `)/gm, ' ')`
    
    pattern = re.compile(r'let data = cols\[j\]\.innerText\.replace\(\/\([\s\S]*?\)\/gm,\s*\' \'\)\.replace\(\/"\/g,\s*\'""\'\);')
    replacement = "let data = cols[j].innerText.replace(/(\\r\\n|\\n|\\r)/gm, ' ').replace(/\"/g, '\"\"');"
    
    new_content = pattern.sub(replacement, content)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print(f"Fixed {filename}")
