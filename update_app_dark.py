import os

path = 'src/App.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('bg-slate-50 text-slate-900', 'bg-[#050505] text-white')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
