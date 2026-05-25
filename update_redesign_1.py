import os
import shutil

source_image = r"C:\Users\rgang\.gemini\antigravity\brain\2b71edcc-6e9d-40e8-b484-780132c8cadc\saas_dashboard_mockup_1779720373603.png"
dest_image = r"c:\Users\rgang\.gemini\antigravity\playground\binary-shepard\primesource-landing\public\dashboard-mockup.png"

shutil.copy2(source_image, dest_image)

components_dir = r"c:\Users\rgang\.gemini\antigravity\playground\binary-shepard\primesource-landing\src\components"

files = {
    'HeroSection.tsx': '''import { motion } from 'framer-motion';
import { ArrowRight, CheckCircle2 } from 'lucide-react';

export default function HeroSection() {
  return (
    <section className="pt-32 pb-20 px-6 min-h-[90vh] flex flex-col items-center relative overflow-hidden bg-[#050505]">
      {/* Background glow */}
      <div className="absolute top-1/3 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[500px] bg-primary-500/20 rounded-[100%] blur-[120px] opacity-60 pointer-events-none" />
      
      <div className="max-w-5xl mx-auto text-center relative z-10 w-full">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, ease: "easeOut" }}
        >
          <span className="px-4 py-1.5 rounded-full border border-primary-500/30 bg-primary-500/10 text-primary-400 text-sm font-semibold mb-8 inline-block tracking-wide">
            NEXT-GEN B2B INTELLIGENCE
          </span>
          <h1 className="text-5xl md:text-7xl font-bold tracking-tight mb-8 leading-[1.1] text-white">
            Fresh Business Leads <br className="hidden md:block"/> for Faster Growth.
          </h1>
          <p className="text-xl text-gray-400 mb-12 max-w-2xl mx-auto leading-relaxed">
            I build intelligent solutions that help businesses find their next customers, scale their pipelines, and accelerate revenue—faster than ever before.
          </p>
          
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-16">
            <a href="https://primesource.tech" className="w-full sm:w-auto px-8 py-4 btn-luminescent rounded-full font-medium flex items-center justify-center gap-2 group text-base shadow-[0_0_30px_rgba(16,185,129,0.3)]">
              Explore Prime Source
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </a>
            <a href="#contact" className="w-full sm:w-auto px-8 py-4 bg-white/5 border border-white/10 text-white rounded-full font-medium hover:bg-white/10 shadow-sm transition-colors text-base">
              Contact Me
            </a>
          </div>

          <div className="flex flex-wrap items-center justify-center gap-8 text-sm font-medium text-gray-400 mb-20">
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-action-500" /> Live Data Sync</div>
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-action-500" /> Verified Contacts</div>
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-action-500" /> Instant Pipeline</div>
          </div>
        </motion.div>

        {/* Dashboard Mockup Image */}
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
        </motion.div>
      </div>
    </section>
  );
}
''',

    'FounderIntroduction.tsx': '''import { motion } from 'framer-motion';
import { Target, Zap, TrendingUp, ChevronRight } from 'lucide-react';

export default function FounderIntroduction() {
  return (
    <section id="about" className="py-32 px-6 border-t border-white/5 relative overflow-hidden">
      <div className="absolute left-0 top-1/2 -translate-y-1/2 w-[400px] h-[400px] bg-action-500/10 rounded-full blur-[100px] opacity-30 pointer-events-none" />
      
      <div className="max-w-7xl mx-auto">
        <div className="grid lg:grid-cols-[1fr_1.5fr] gap-16 items-start">
          
          {/* Editorial Headshot Column */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            className="relative"
          >
            <div className="aspect-[4/5] rounded-3xl overflow-hidden glass-panel relative group">
              <div className="absolute inset-0 bg-gradient-to-b from-transparent to-[#050505]/80 z-10" />
              {/* Headshot Placeholder */}
              <div className="w-full h-full bg-slate-800 flex items-center justify-center">
                <span className="text-gray-500 font-mono text-sm uppercase tracking-widest">[Insert Headshot Here]</span>
              </div>
              
              <div className="absolute bottom-0 left-0 w-full p-8 z-20">
                <h3 className="text-2xl font-bold text-white mb-1">Rishen Gangen</h3>
                <p className="text-primary-400 font-medium">Founder, Prime Source</p>
              </div>
            </div>
          </motion.div>
          
          {/* Story Column */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            className="pt-8"
          >
            <h2 className="text-4xl md:text-5xl font-bold mb-8 text-white leading-tight">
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
            </div>
            
            <div className="flex flex-wrap gap-3 mb-16">
              {['Business Development', 'SaaS Builder', 'Telecommunications', 'Strategic Prospecting'].map((tag) => (
                <span key={tag} className="px-4 py-2 rounded-full bg-white/5 border border-white/10 text-sm font-medium text-gray-300">
                  {tag}
                </span>
              ))}
            </div>

            <div className="grid sm:grid-cols-2 gap-6">
              {[
                { icon: Target, title: 'Strategic Targeting', desc: 'A decade of B2B sales cycle optimization.' },
                { icon: Zap, title: 'Modern Tech', desc: 'Building platforms that eliminate manual prospecting.' }
              ].map((item, i) => (
                <div key={i} className="p-6 rounded-2xl bg-white/5 border border-white/10">
                  <item.icon className="w-6 h-6 text-primary-400 mb-4" />
                  <h3 className="font-semibold mb-2 text-white">{item.title}</h3>
                  <p className="text-sm text-gray-400">{item.desc}</p>
                </div>
              ))}
            </div>

          </motion.div>
        </div>
      </div>
    </section>
  );
}
'''
}

for filename, content in files.items():
    with open(os.path.join(components_dir, filename), 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated Hero and Founder sections")
