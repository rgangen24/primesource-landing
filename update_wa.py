import os

path = 'src/components/ContactSection.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('https://wa.me/27820000000', 'https://wa.me/27682928882')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
