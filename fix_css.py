import os

path = 'src/index.css'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
    '@apply bg-background text-slate-900 antialiased selection:bg-primary-500/30 selection:text-primary-900;',
    '@apply bg-background text-slate-900 antialiased;\n  }\n  ::selection {\n    @apply bg-primary-500/30 text-primary-900;'
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
