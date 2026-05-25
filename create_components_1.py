import os

components_dir = 'src/components'
os.makedirs(components_dir, exist_ok=True)

files = {
    'Navbar.tsx': '''import { Menu } from 'lucide-react';
import { motion } from 'framer-motion';

export default function Navbar() {
  return (
    <nav className="fixed top-0 w-full z-50 bg-[#050505]/70 backdrop-blur-md border-b border-white/5">
      <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
        <motion.div 
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="text-xl font-bold tracking-tight"
        >
          Prime<span className="text-primary">Source</span>
        </motion.div>
        
        <motion.div 
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="hidden md:flex items-center gap-8"
        >
          <a href="#features" className="text-sm text-gray-400 hover:text-white transition-colors">Platform</a>
          <a href="#about" className="text-sm text-gray-400 hover:text-white transition-colors">About</a>
          <a href="#contact" className="text-sm text-gray-400 hover:text-white transition-colors">Contact</a>
          <a href="https://primesource.tech" className="px-5 py-2.5 bg-white text-black text-sm font-medium rounded-full hover:bg-gray-200 transition-colors">
            Get Started
          </a>
        </motion.div>
        
        <button className="md:hidden text-gray-400">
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
    <section className="pt-32 pb-20 px-6 min-h-[90vh] flex flex-col justify-center relative overflow-hidden">
      {/* Background glow */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-primary/20 rounded-full blur-[120px] opacity-50 pointer-events-none" />
      
      <div className="max-w-4xl mx-auto text-center relative z-10">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
        >
          <span className="px-4 py-1.5 rounded-full border border-primary/30 bg-primary/10 text-primary text-sm font-medium mb-8 inline-block">
            B2B Intelligence Platform
          </span>
          <h1 className="text-5xl md:text-7xl font-bold tracking-tight mb-8 leading-tight">
            Fresh Business Leads <br className="hidden md:block"/> for Faster Growth.
          </h1>
          <p className="text-xl text-gray-400 mb-12 max-w-2xl mx-auto leading-relaxed">
            Hi, I'm Rishen Gangen. I build intelligent solutions that help businesses find their next customers, scale their pipelines, and accelerate revenue.
          </p>
          
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-16">
            <a href="https://primesource.tech" className="w-full sm:w-auto px-8 py-4 bg-primary text-white rounded-full font-medium flex items-center justify-center gap-2 hover:bg-blue-600 transition-colors group">
              Explore Prime Source
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </a>
            <a href="#contact" className="w-full sm:w-auto px-8 py-4 bg-white/5 border border-white/10 text-white rounded-full font-medium hover:bg-white/10 transition-colors">
              Contact Me
            </a>
          </div>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-8 text-sm text-gray-500">
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-primary" /> Live Data</div>
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-primary" /> Verified Contacts</div>
            <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-primary" /> Built for Modern Sales</div>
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
    <section id="about" className="py-24 px-6 border-t border-white/5 relative">
      <div className="max-w-7xl mx-auto grid lg:grid-cols-2 gap-16 items-center">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          whileInView={{ opacity: 1, x: 0 }}
          viewport={{ once: true }}
        >
          <h2 className="text-4xl md:text-5xl font-bold mb-6">Builder. Consultant.<br/>Growth Partner.</h2>
          <p className="text-gray-400 text-lg leading-relaxed mb-8">
            I don't just sell software; I build engines for growth. My focus is on leveraging modern technology to solve the oldest problem in business: finding the right customers at the right time.
          </p>
          <p className="text-gray-400 text-lg leading-relaxed mb-8">
            Whether you're an agency, a consultancy, or a scaling B2B enterprise, I understand what it takes to build a reliable, scalable sales pipeline.
          </p>
          <div className="flex flex-wrap gap-3">
            {['Business Development', 'Tech Consultant', 'SaaS Builder'].map((tag) => (
              <span key={tag} className="px-4 py-2 rounded-full bg-white/5 border border-white/10 text-sm font-medium text-gray-300">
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
            { icon: Target, title: 'Strategic Targeting', desc: 'Precision-focused lead generation that eliminates wasted effort.' },
            { icon: Zap, title: 'Modern Technology', desc: 'Leveraging cutting-edge tech to automate your prospecting.' },
            { icon: TrendingUp, title: 'Revenue Acceleration', desc: 'Building systems that predictably scale your pipeline.' }
          ].map((item, i) => (
            <div key={i} className="p-6 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-sm flex gap-4">
              <div className="w-12 h-12 rounded-full bg-primary/20 flex items-center justify-center shrink-0">
                <item.icon className="w-6 h-6 text-primary" />
              </div>
              <div>
                <h3 className="font-semibold mb-2">{item.title}</h3>
                <p className="text-sm text-gray-400 leading-relaxed">{item.desc}</p>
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

for filename, content in files.items():
    with open(os.path.join(components_dir, filename), 'w', encoding='utf-8') as f:
        f.write(content)

print("Created first batch of components successfully")
