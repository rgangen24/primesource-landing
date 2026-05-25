import os
import re

components_dir = 'src/components'
app_path = 'src/App.tsx'
css_path = 'src/index.css'

# 1. ADD SMOOTH SCROLL TO INDEX.CSS
with open(css_path, 'r', encoding='utf-8') as f:
    css_content = f.read()

if 'scroll-behavior: smooth;' not in css_content:
    css_content += "\nhtml {\n  scroll-behavior: smooth;\n}\n"
    with open(css_path, 'w', encoding='utf-8') as f:
        f.write(css_content)

# 2. UNIFY SECTION PADDINGS & ADD SUBTLE BACKGROUND ALTERNATIONS
components = ['Features.tsx', 'Benefits.tsx', 'FounderIntroduction.tsx', 'ContactSection.tsx']

for comp in components:
    path = os.path.join(components_dir, comp)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace any arbitrary py-X with standardized py-24 md:py-32
    content = re.sub(r'py-\d+', 'py-24 md:py-32', content)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

# Specifically add a subtle background shift to Benefits and Contact to create flow
benefits_path = os.path.join(components_dir, 'Benefits.tsx')
with open(benefits_path, 'r', encoding='utf-8') as f:
    content = f.read()
    # If not already having a bg color, add one to create zebra striping
    if 'bg-[#0a0a0a]' not in content:
        content = content.replace('className="py-24 md:py-32 px-6 border-t border-white/5 relative"', 'className="py-24 md:py-32 px-6 border-t border-white/5 relative bg-[#0a0a0a]"')
with open(benefits_path, 'w', encoding='utf-8') as f:
    f.write(content)

contact_path = os.path.join(components_dir, 'ContactSection.tsx')
with open(contact_path, 'r', encoding='utf-8') as f:
    content = f.read()
    if 'bg-[#0a0a0a]' not in content:
        content = content.replace('className="py-24 md:py-32 px-6 border-t border-white/5"', 'className="py-24 md:py-32 px-6 border-t border-white/5 bg-[#0a0a0a]"')
with open(contact_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Unified paddings, added smooth scrolling, and optimized section flow backgrounds.")
