import os

path = 'src/components/ContactSection.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('Twitter', 'MessageCircle')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
