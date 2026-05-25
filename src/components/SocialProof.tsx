import { motion } from 'framer-motion';
import { ShieldCheck, Server, Lock } from 'lucide-react';

export default function SocialProof() {
  return (
    <section className="py-24 px-6 relative overflow-hidden">
      <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-primary-500/10 rounded-full blur-[100px] opacity-30 pointer-events-none" />
      
      <div className="max-w-7xl mx-auto text-center relative z-10">
        <h2 className="text-3xl md:text-4xl font-bold mb-12 text-white">The Standard for Modern Sales Teams.</h2>
        
        <div className="flex flex-wrap justify-center gap-6 md:gap-12">
          {[
            { icon: ShieldCheck, text: 'Always Accurate (Live Sync)' },
            { icon: Server, text: 'Built for Massive Scale' },
            { icon: Lock, text: 'Enterprise-Grade Security' }
          ].map((item, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 10 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className="flex items-center gap-3 px-6 py-3 rounded-full bg-white/5 border border-white/10 shadow-sm"
            >
              <item.icon className="w-5 h-5 text-action-500" />
              <span className="text-sm font-semibold text-gray-300">{item.text}</span>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
