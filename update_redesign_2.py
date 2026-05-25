import os

components_dir = 'src/components'

files = {
    'Features.tsx': '''import { motion } from 'framer-motion';
import { Activity, Users, Lightbulb, ArrowUpRight } from 'lucide-react';

export default function Features() {
  return (
    <section id="features" className="py-32 px-6 border-t border-white/5 relative">
      <div className="max-w-7xl mx-auto">
        <div className="mb-20">
          <h2 className="text-4xl md:text-6xl font-bold mb-6 text-white tracking-tight">Your Unfair Advantage.</h2>
          <p className="text-gray-400 text-xl max-w-2xl leading-relaxed">
            Prime Source is designed to eliminate the friction in prospecting. We provide the accurate, live data you need to close more deals.
          </p>
        </div>

        {/* Bento Box Grid */}
        <div className="grid md:grid-cols-3 gap-6 auto-rows-[300px]">
          
          {/* Box 1 (Spans 2 columns) */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="md:col-span-2 rounded-3xl bg-gradient-to-br from-white/5 to-white/[0.01] border border-white/10 p-10 relative overflow-hidden group hover:border-white/20 transition-all"
          >
            <div className="absolute top-0 right-0 w-64 h-64 bg-primary-500/10 rounded-full blur-[80px] group-hover:bg-primary-500/20 transition-colors" />
            <div className="relative z-10 h-full flex flex-col justify-between">
              <div className="w-14 h-14 rounded-2xl bg-primary-500/20 flex items-center justify-center border border-primary-500/30">
                <Activity className="w-7 h-7 text-primary-400" />
              </div>
              <div>
                <h3 className="text-3xl font-bold mb-4 text-white tracking-tight">Zero Data Decay</h3>
                <p className="text-gray-400 text-lg max-w-md leading-relaxed">Real-time insights and live data syncs prevent bounced emails and wasted effort.</p>
              </div>
            </div>
          </motion.div>

          {/* Box 2 */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.1 }}
            className="rounded-3xl bg-white/5 border border-white/10 p-10 relative overflow-hidden group hover:border-white/20 transition-all flex flex-col justify-between"
          >
            <div className="w-14 h-14 rounded-2xl bg-action-500/20 flex items-center justify-center border border-action-500/30">
              <Users className="w-7 h-7 text-action-400" />
            </div>
            <div>
              <h3 className="text-2xl font-bold mb-3 text-white tracking-tight">Direct Contact Info</h3>
              <p className="text-gray-400 leading-relaxed">Reach decision-makers instantly.</p>
            </div>
          </motion.div>

          {/* Box 3 */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="rounded-3xl bg-white/5 border border-white/10 p-10 relative overflow-hidden group hover:border-white/20 transition-all flex flex-col justify-between"
          >
            <div className="w-14 h-14 rounded-2xl bg-purple-500/20 flex items-center justify-center border border-purple-500/30">
              <Lightbulb className="w-7 h-7 text-purple-400" />
            </div>
            <div>
              <h3 className="text-2xl font-bold mb-3 text-white tracking-tight">Actionable Intelligence</h3>
              <p className="text-gray-400 leading-relaxed">Website links, review scores, and metrics at a glance.</p>
            </div>
          </motion.div>

          {/* Box 4 (Spans 2 columns) */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.3 }}
            className="md:col-span-2 rounded-3xl bg-primary-900/30 border border-primary-500/20 p-10 relative overflow-hidden group hover:border-primary-500/30 transition-all flex items-center justify-between"
          >
            <div className="relative z-10">
              <h3 className="text-3xl font-bold mb-2 text-white tracking-tight">Ready to scale?</h3>
              <p className="text-gray-400 text-lg">Join the businesses scaling their revenue.</p>
            </div>
            <a href="https://primesource.tech" className="w-16 h-16 rounded-full bg-white text-black flex items-center justify-center group-hover:scale-110 transition-transform">
              <ArrowUpRight className="w-8 h-8" />
            </a>
          </motion.div>

        </div>
      </div>
    </section>
  );
}
''',

    'Benefits.tsx': '''import { motion } from 'framer-motion';
import { Clock, Globe, MessageSquare, Rocket } from 'lucide-react';

export default function Benefits() {
  return (
    <section className="py-32 px-6 border-t border-white/5 relative">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-3xl md:text-5xl font-bold mb-20 text-center text-white tracking-tight">Built for Speed. <span className="text-gray-500">Designed for Scale.</span></h2>
        
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-x-8 gap-y-16">
          {[
            { icon: Clock, title: 'Save Time', desc: 'Stop hunting for emails. Start selling. Reclaim hours every single day.' },
            { icon: Globe, title: 'Reach More', desc: 'Instantly generate lists of highly targeted prospects across sectors.' },
            { icon: MessageSquare, title: 'Better Outreach', desc: 'Use accurate, enriched data to personalize cold outreach effectively.' },
            { icon: Rocket, title: 'Scale Efficiently', desc: 'Empower your entire sales team with a limitless, high-quality pipeline.' }
          ].map((benefit, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className="relative"
            >
              <div className="w-12 h-12 rounded-xl bg-white/5 border border-white/10 flex items-center justify-center mb-6">
                <benefit.icon className="w-6 h-6 text-primary-400" />
              </div>
              <h3 className="font-bold text-xl mb-3 text-white">{benefit.title}</h3>
              <p className="text-gray-400 leading-relaxed">{benefit.desc}</p>
            </motion.div>
          ))}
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

print("Updated Features to Bento Box and Benefits to matching layout")
