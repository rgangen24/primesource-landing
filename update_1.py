import os

components_dir = 'src/components'
root_dir = '.'

tailwind_config = '''/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: '#f8fafc',
        primary: {
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1e40af',
          800: '#1e3a8a',
          900: '#0f172a',
        },
        action: {
          500: '#10b981',
          600: '#059669',
        }
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      }
    },
  },
  plugins: [],
}
'''

index_css = '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  body {
    @apply bg-background text-slate-900 antialiased selection:bg-primary-500/30 selection:text-primary-900;
  }
}

.glass-panel {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.8);
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.text-gradient {
  background: linear-gradient(135deg, #1e3a8a, #2563eb);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.btn-luminescent {
  background: linear-gradient(135deg, #10b981, #059669);
  color: white;
  border: none;
  box-shadow: 0 4px 6px -1px rgba(16, 185, 129, 0.3);
  transition: all 200ms ease;
}

.btn-luminescent:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 15px -3px rgba(16, 185, 129, 0.4), 0 0 15px rgba(16, 185, 129, 0.4);
}
'''

files = {
    'Navbar.tsx': '''import { Menu } from 'lucide-react';
import { motion } from 'framer-motion';

export default function Navbar() {
  return (
    <nav className="fixed top-0 w-full z-50 bg-white/80 backdrop-blur-md border-b border-slate-200">
      <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
        <motion.div 
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="text-xl font-bold tracking-tight text-primary-900"
        >
          Prime<span className="text-primary-600">Source</span>
        </motion.div>
        
        <motion.div 
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="hidden md:flex items-center gap-8"
        >
          <a href="#features" className="text-sm text-slate-600 hover:text-primary-600 font-medium transition-colors">Platform</a>
          <a href="#about" className="text-sm text-slate-600 hover:text-primary-600 font-medium transition-colors">About</a>
          <a href="#contact" className="text-sm text-slate-600 hover:text-primary-600 font-medium transition-colors">Contact</a>
          <a href="https://primesource.tech" className="px-5 py-2.5 btn-luminescent text-sm font-medium rounded-full">
            Get Started
          </a>
        </motion.div>
        
        <button className="md:hidden text-slate-600">
          <Menu />
        </button>
      </div>
    </nav>
  );
}
''',
    
    'HeroSection.tsx': '''import { motion } from 'framer-motion';
import { ArrowRight, CheckCircle2 } from 'lucide-react';

export default function HeroSection() {
  return (
    <section className="pt-32 pb-20 px-6 min-h-[90vh] flex flex-col justify-center relative overflow-hidden bg-slate-50">
      {/* Background glow */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-primary-500/10 rounded-full blur-[120px] opacity-70 pointer-events-none" />
      
      <div className="max-w-4xl mx-auto text-center relative z-10">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
        >
          <span className="px-4 py-1.5 rounded-full border border-primary-500/20 bg-primary-500/10 text-primary-700 text-sm font-semibold mb-8 inline-block">
            B2B Intelligence Platform
          </span>
          <h1 className="text-5xl md:text-7xl font-bold tracking-tight mb-8 leading-tight text-primary-900">
            Fresh Business Leads <br className="hidden md:block"/> for Faster Growth.
          </h1>
          <p className="text-xl text-slate-600 mb-12 max-w-2xl mx-auto leading-relaxed">
            I build intelligent solutions that help businesses find their next customers, scale their pipelines, and accelerate revenue—faster than ever before.
          </p>
          
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-16">
            <a href="https://primesource.tech" className="w-full sm:w-auto px-8 py-4 btn-luminescent rounded-full font-medium flex items-center justify-center gap-2 group text-base">
              Explore Prime Source
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </a>
            <a href="#contact" className="w-full sm:w-auto px-8 py-4 bg-white border border-slate-200 text-slate-700 rounded-full font-medium hover:bg-slate-50 hover:text-primary-600 shadow-sm transition-colors text-base">
              Contact Me
            </a>
          </div>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-8 text-sm font-medium text-slate-500">
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-action-500" /> Live Data Sync</div>
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-action-500" /> Verified Contacts</div>
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-action-500" /> Instant Pipeline</div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
''',

    'FounderIntroduction.tsx': '''import { motion } from 'framer-motion';
import { Target, Zap, TrendingUp } from 'lucide-react';

export default function FounderIntroduction() {
  return (
    <section id="about" className="py-24 px-6 border-t border-slate-200 bg-white relative">
      <div className="max-w-7xl mx-auto grid lg:grid-cols-2 gap-16 items-center">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          whileInView={{ opacity: 1, x: 0 }}
          viewport={{ once: true }}
        >
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-primary-900 text-gradient">Builder. Consultant.<br/>Growth Partner.</h2>
          <p className="text-slate-600 text-lg leading-relaxed mb-6">
            I'm Rishen — a builder and business development professional obsessed with one thing: connecting the right businesses with the right opportunities, faster than ever before.
          </p>
          <p className="text-slate-600 text-lg leading-relaxed mb-6">
            Over the years working across sales, tech, and consulting, I saw the same problem everywhere — businesses wasting hours on outdated prospect lists, cold outreach that never converts, and pipeline that just doesn't grow.
          </p>
          <p className="text-slate-600 text-lg leading-relaxed mb-8">
            So I built Prime Source. A platform designed to give any business — from solo entrepreneurs to enterprise sales teams — immediate access to verified, live business intelligence without the manual grind. I don't just sell the platform. I use it. I understand sales cycles, what decision-makers need, and how to turn data into revenue.
          </p>
          <div className="flex flex-wrap gap-3">
            {['Business Development', 'SaaS Builder', 'Telecommunications', 'Strategic Prospecting'].map((tag) => (
              <span key={tag} className="px-4 py-2 rounded-full bg-slate-100 border border-slate-200 text-sm font-medium text-slate-700">
                {tag}
              </span>
            ))}
          </div>
        </motion.div>
        
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          whileInView={{ opacity: 1, x: 0 }}
          viewport={{ once: true }}
          className="grid gap-6"
        >
          {[
            { icon: Target, title: 'Strategic Targeting', desc: 'Over a decade of experience optimizing the full B2B sales cycle from prospecting to closing high-value deals.' },
            { icon: Zap, title: 'Modern Technology', desc: 'Building location-based platforms providing qualified daily leads, reducing manual prospecting time dramatically.' },
            { icon: TrendingUp, title: 'Revenue Acceleration', desc: 'Consistently exceeding targets, executing go-to-market strategies, and opening new revenue channels.' }
          ].map((item, i) => (
            <div key={i} className="p-6 rounded-2xl glass-panel flex gap-4">
              <div className="w-12 h-12 rounded-full bg-primary-50 flex items-center justify-center shrink-0 border border-primary-100">
                <item.icon className="w-6 h-6 text-primary-600" />
              </div>
              <div>
                <h3 className="font-semibold mb-2 text-primary-900">{item.title}</h3>
                <p className="text-sm text-slate-600 leading-relaxed">{item.desc}</p>
              </div>
            </div>
          ))}
        </motion.div>
      </div>
    </section>
  );
}
'''
}

with open(os.path.join(root_dir, 'tailwind.config.js'), 'w', encoding='utf-8') as f:
    f.write(tailwind_config)

with open(os.path.join(root_dir, 'src/index.css'), 'w', encoding='utf-8') as f:
    f.write(index_css)

for filename, content in files.items():
    with open(os.path.join(components_dir, filename), 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated config and first batch of components")
