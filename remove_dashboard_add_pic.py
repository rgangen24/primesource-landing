import os

components_dir = 'src/components'
hero_path = os.path.join(components_dir, 'HeroSection.tsx')
founder_path = os.path.join(components_dir, 'FounderIntroduction.tsx')

# --- UPDATE HERO SECTION (REMOVE DASHBOARD) ---
with open(hero_path, 'r', encoding='utf-8') as f:
    hero_content = f.read()

# The dashboard mockup block to remove
dashboard_block = '''        {/* Dashboard Mockup Image */}
        <motion.div
          initial={{ opacity: 0, y: 40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.2, ease: "easeOut" }}
          className="relative mx-auto max-w-5xl rounded-2xl border border-white/10 shadow-2xl overflow-hidden glass-panel"
        >
          <div className="absolute inset-0 bg-gradient-to-t from-[#050505] via-transparent to-transparent z-10 opacity-60"></div>
          <img 
            src="/dashboard-mockup.png" 
            alt="Prime Source Dashboard Interface" 
            className="w-full h-auto object-cover transform hover:scale-[1.02] transition-transform duration-700"
          />
        </motion.div>'''

if dashboard_block in hero_content:
    hero_content = hero_content.replace(dashboard_block, '')
else:
    # If exact match fails, let's just do a string split since it's at the end
    hero_content = hero_content.split('{/* Dashboard Mockup Image */}')[0] + "      </div>\n    </section>\n  );\n}\n"

with open(hero_path, 'w', encoding='utf-8') as f:
    f.write(hero_content)


# --- UPDATE FOUNDER SECTION (ADD IMAGE TAG) ---
with open(founder_path, 'r', encoding='utf-8') as f:
    founder_content = f.read()

placeholder_block = '''              {/* Headshot Placeholder */}
              <div className="w-full h-full bg-slate-800 flex items-center justify-center">
                <span className="text-gray-500 font-mono text-sm uppercase tracking-widest">[Insert Headshot Here]</span>
              </div>'''

new_image_block = '''              <img src="/profile.jpg" alt="Rishen Gangen" className="w-full h-full object-cover object-top" />'''

founder_content = founder_content.replace(placeholder_block, new_image_block)

with open(founder_path, 'w', encoding='utf-8') as f:
    f.write(founder_content)

