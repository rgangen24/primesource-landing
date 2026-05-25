import os

components_dir = 'src/components'

# 1. Update Features.tsx
path = os.path.join(components_dir, 'Features.tsx')
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("prevent bounced emails and wasted effort", "prevent dead ends and wasted effort")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

# 2. Update Benefits.tsx
path = os.path.join(components_dir, 'Benefits.tsx')
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("Stop hunting for emails.", "Stop hunting for contact details.")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

# 3. Update ContactSection.tsx
path = os.path.join(components_dir, 'ContactSection.tsx')
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old_mail_icon = '<Mail className="w-6 h-6 text-gray-300 group-hover:scale-110 transition-transform" />'
new_mail_icon = '''<svg viewBox="0 0 24 24" className="w-6 h-6 group-hover:scale-110 transition-transform" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" xmlns="http://www.w3.org/2000/svg">
                <rect width="20" height="16" x="2" y="4" rx="2" fill="#0078d4" stroke="#0078d4" />
                <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" stroke="#FFFFFF" />
              </svg>'''

if old_mail_icon in content:
    content = content.replace(old_mail_icon, new_mail_icon)
    
# Remove lucide import if not used anymore
# Wait, let's keep it simple, just replace the tag.

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated false promises and email icon.")
