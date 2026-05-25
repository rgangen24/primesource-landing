import { motion } from 'framer-motion';
import { Clock, Globe, MessageSquare, Rocket } from 'lucide-react';

export default function Benefits() {
  return (
    <section className="py-24 md:py-32 px-6 border-t border-white/5 relative bg-[#0a0a0a]">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-3xl md:text-5xl font-bold mb-20 text-center text-white tracking-tight">Built for Speed. <span className="text-gray-500">Designed for Scale.</span></h2>
        
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-x-8 gap-y-16">
          {[
            { icon: Clock, title: 'Save Time', desc: 'Stop hunting for contact details. Start selling. Reclaim hours every single day.' },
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
