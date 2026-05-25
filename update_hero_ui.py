import os

path = 'src/components/HeroSection.tsx'

content = '''import { motion } from 'framer-motion';
import { ArrowRight, CheckCircle2 } from 'lucide-react';

export default function HeroSection() {
  return (
    <section className="pt-32 pb-20 px-6 min-h-[90vh] flex flex-col items-center relative overflow-hidden bg-[#050505]">
      {/* Background glow */}
      <div className="absolute top-1/3 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-primary-500/20 rounded-full blur-[150px] opacity-40 pointer-events-none" />
      
      <div className="max-w-5xl mx-auto text-center relative z-10 w-full">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, ease: "easeOut" }}
          className="flex flex-col items-center"
        >
          {/* Badge */}
          <div className="px-5 py-2 rounded-full border border-white/10 bg-white/5 backdrop-blur-sm text-gray-300 text-xs font-bold uppercase tracking-[0.2em] mb-10 flex items-center gap-2 shadow-[0_0_20px_rgba(255,255,255,0.05)]">
            <span className="w-2 h-2 rounded-full bg-action-500 animate-pulse" />
            Next-Gen B2B Intelligence
          </div>

          {/* Headline */}
          <h1 className="text-5xl md:text-6xl lg:text-7xl font-extrabold tracking-tighter mb-8 leading-[1.1] text-white">
            Fresh Business Leads That <br className="hidden md:block"/> 
            Help You <span className="text-transparent bg-clip-text bg-gradient-to-r from-action-400 to-primary-500">Reach Real Customers.</span>
          </h1>
          
          {/* Subheadline */}
          <p className="text-xl md:text-2xl text-gray-400 mb-12 max-w-3xl mx-auto leading-relaxed font-medium">
            Get up-to-date company contact details so you can connect, call, and sell faster.
          </p>
          
          {/* CTAs */}
          <div className="flex flex-col sm:flex-row items-center justify-center gap-6 mb-20 w-full sm:w-auto">
            <a href="https://primesource.tech" className="w-full sm:w-auto px-10 py-5 bg-action-500 hover:bg-action-400 text-black rounded-full font-bold flex items-center justify-center gap-3 group text-lg transition-all shadow-[0_0_40px_rgba(16,185,129,0.3)] hover:shadow-[0_0_60px_rgba(16,185,129,0.5)] hover:-translate-y-1">
              Explore Prime Source
              <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </a>
            <a href="#contact" className="w-full sm:w-auto px-10 py-5 bg-transparent border border-white/20 text-white hover:bg-white/5 rounded-full font-bold transition-all text-lg hover:-translate-y-1">
              Contact Me
            </a>
          </div>

          {/* Social Proof / Checkmarks */}
          <div className="flex flex-wrap items-center justify-center gap-8 md:gap-12 text-sm md:text-base font-semibold text-gray-400 mb-4">
            <div className="flex items-center gap-3"><CheckCircle2 className="w-5 h-5 text-action-500" /> Live Data Sync</div>
            <div className="flex items-center gap-3"><CheckCircle2 className="w-5 h-5 text-action-500" /> Verified Contacts</div>
            <div className="flex items-center gap-3"><CheckCircle2 className="w-5 h-5 text-action-500" /> Instant Pipeline</div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
'''

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

