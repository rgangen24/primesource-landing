import os

path = 'src/components/HeroSection.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old_text = '''          <h1 className="text-5xl md:text-7xl font-bold tracking-tight mb-8 leading-[1.1] text-white">
            Fresh Business Leads <br className="hidden md:block"/> for Faster Growth.
          </h1>
          <p className="text-xl text-gray-400 mb-12 max-w-2xl mx-auto leading-relaxed">
            I build intelligent solutions that help businesses find their next customers, scale their pipelines, and accelerate revenue—faster than ever before.
          </p>'''

new_text = '''          <h1 className="text-5xl md:text-6xl lg:text-7xl font-bold tracking-tight mb-8 leading-[1.1] text-white">
            Fresh Business Leads That Help You <br className="hidden md:block"/> Reach Real Customers.
          </h1>
          <p className="text-xl text-gray-400 mb-12 max-w-2xl mx-auto leading-relaxed">
            Get up-to-date company contact details so you can connect, call, and sell faster.
          </p>'''

if old_text in content:
    content = content.replace(old_text, new_text)
else:
    print("Warning: Exact text not found!")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

