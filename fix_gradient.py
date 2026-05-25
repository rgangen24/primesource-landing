import os

path = 'src/components/HeroSection.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old_text = 'Help You <span className="text-transparent bg-clip-text bg-gradient-to-r from-action-400 to-primary-500">Reach Real Customers.</span>'
new_text = 'Help You <span className="text-[#10b981]">Reach Real Customers.</span>'

if old_text in content:
    content = content.replace(old_text, new_text)
else:
    print("Exact text not found! Trying a broader search...")
    import re
    content = re.sub(r'Help You <span className="text-transparent[^>]+>Reach Real Customers\.</span>', 'Help You <span className="text-[#10b981]">Reach Real Customers.</span>', content)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

