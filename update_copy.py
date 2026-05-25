import os

path = 'src/components/FounderIntroduction.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the title and body text
old_text = '''            <h2 className="text-4xl md:text-5xl font-bold mb-8 text-white leading-tight">
              Builder. Consultant.<br/>
              <span className="text-gradient">Growth Partner.</span>
            </h2>
            
            <div className="space-y-6 text-gray-400 text-lg leading-relaxed mb-10">
              <p>
                I'm a builder and business development professional obsessed with one thing: connecting the right businesses with the right opportunities, faster than ever before.
              </p>
              <p>
                Over the years working across sales, tech, and consulting, I saw the same problem everywhere — businesses wasting hours on outdated prospect lists, cold outreach that never converts, and pipeline that just doesn't grow.
              </p>
              <p className="text-white font-medium border-l-2 border-primary-500 pl-6 my-8">
                So I built Prime Source. A platform designed to give any business immediate access to verified, live business intelligence without the manual grind.
              </p>
              <p>
                I don't just sell the platform. I use it. I understand sales cycles, what decision-makers need, and how to turn data into revenue.
              </p>
            </div>'''

new_text = '''            <h2 className="text-3xl md:text-4xl font-bold mb-8 text-white leading-tight">
              Most businesses don't struggle to sell.<br/>
              <span className="text-primary-400">They struggle to get the right contact details.</span>
            </h2>
            
            <div className="space-y-5 text-gray-400 text-lg leading-relaxed mb-10">
              <p>
                After years in sales and business development, I saw the same problem over and over - wasted hours on outdated lists, wrong numbers, addresses, and leads that were never usable in the first place.
              </p>
              
              <div className="border-l-2 border-primary-500 pl-6 my-8 py-2">
                <p className="text-white font-bold text-xl mb-3">So I built Prime Source.</p>
                <p>
                  A simple platform that gives businesses access to up-to-date company information, including verified contact details like phone numbers, websites, addresses, reviews and ratings.
                </p>
              </div>

              <div className="font-semibold text-gray-200 space-y-1">
                <p>No bloated databases.</p>
                <p>No outdated lists.</p>
                <p>No guessing.</p>
              </div>

              <p className="pt-4">
                Just clean, usable business data that helps you reach the right people faster. I built it from real sales experience - where time matters, and every wrong lead costs momentum.
              </p>

              <div className="mt-8 p-6 rounded-2xl bg-white/5 border border-white/10 relative overflow-hidden group">
                <div className="absolute top-0 left-0 w-2 h-full bg-primary-500" />
                <p className="text-white text-lg font-medium italic mb-4 relative z-10">
                  "Because in sales, it’s simple: if you can’t reach them, you can’t sell to them."
                </p>
                <p className="text-primary-400 font-bold text-xl tracking-wide relative z-10">
                  Less searching. More reaching. More selling.
                </p>
              </div>
            </div>'''

if old_text in content:
    content = content.replace(old_text, new_text)
else:
    print("Warning: Could not find exact old text. Writing to file might fail to update properly.")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

