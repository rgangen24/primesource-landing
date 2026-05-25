import os

path = 'src/index.css'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
    '@apply bg-blue-100 text-primary-900;',
    'background-color: #dbeafe;\n    color: #0f172a;'
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
