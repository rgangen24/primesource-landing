import { motion } from 'framer-motion';
import { Target, Zap } from 'lucide-react';

export default function FounderIntroduction() {
  return (
    <section id="about" className="py-24 md:py-32 px-6 border-t border-white/5 relative overflow-hidden">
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
              <img src="/profile.jpg" alt="Rishen Gangen" className="w-full h-full object-cover object-top" />
              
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
            <h2 className="text-3xl md:text-4xl font-bold mb-8 text-white leading-tight">
              Most businesses don't struggle to sell.<br/>
              <span className="text-primary-400">They struggle to get the right contact details.</span>
            </h2>
            
            <div className="space-y-5 text-gray-400 text-lg leading-relaxed mb-10">
              <p>
                After years in sales and business development, I saw the same problem over and over - wasted hours on outdated lists, wrong numbers, addresses, and leads that were never usable in the first place.
              </p>
              
              <div className="border-l-2 border-primary-500 pl-6 my-8 py-24 md:py-32">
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
            </div>
            
            <div className="flex flex-wrap gap-3 mb-16">
              {['Business Development', 'SaaS Builder', 'Telecommunications', 'Strategic Prospecting'].map((tag) => (
                <span key={tag} className="px-4 py-24 md:py-32 rounded-full bg-white/5 border border-white/10 text-sm font-medium text-gray-300">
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
