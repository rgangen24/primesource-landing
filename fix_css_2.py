import os

path = 'src/index.css'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('bg-primary-500/30', 'bg-blue-100')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
