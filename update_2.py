import os

components_dir = 'src/components'

files = {
    'Features.tsx': '''import { motion } from 'framer-motion';
import { Activity, Users, Lightbulb } from 'lucide-react';

export default function Features() {
  return (
    <section id="features" className="py-24 px-6 bg-slate-50 border-t border-slate-200">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-primary-900">Your Unfair Advantage <br className="hidden md:block"/> in B2B Sales.</h2>
          <p className="text-slate-600 text-lg max-w-2xl mx-auto">
            Prime Source is a modern business intelligence platform designed to eliminate the friction in prospecting. We provide the accurate, live data you need to close more deals.
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-6">
          {[
            { icon: Activity, title: 'Zero Data Decay', desc: 'Real-time insights and live data syncs prevent bounced emails and wasted effort.' },
            { icon: Users, title: 'Direct Contact Info', desc: 'Get direct phone numbers, emails, and addresses to reach decision-makers instantly.' },
            { icon: Lightbulb, title: 'Actionable Intelligence', desc: 'Website links, review scores, and company metrics at a glance to personalize your outreach.' }
          ].map((feature, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              whileHover={{ y: -5 }}
              className="p-8 rounded-2xl bg-white border border-slate-200 shadow-sm hover:shadow-md transition-all group"
            >
              <div className="w-14 h-14 rounded-xl bg-primary-50 flex items-center justify-center mb-6 group-hover:bg-primary-100 transition-colors border border-primary-100">
                <feature.icon className="w-7 h-7 text-primary-600" />
              </div>
              <h3 className="text-xl font-semibold mb-4 text-primary-900">{feature.title}</h3>
              <p className="text-slate-600 leading-relaxed">{feature.desc}</p>
            </motion.div>
          ))}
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
    <section className="py-24 px-6 border-y border-slate-200 bg-white">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-4xl font-bold mb-16 text-center text-primary-900">Built for Speed. Designed for Scale.</h2>
        
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-8">
          {[
            { icon: Clock, title: 'Save Prospecting Time', desc: 'Stop hunting for emails. Start selling. Reclaim hours every single day.' },
            { icon: Globe, title: 'Reach More Businesses', desc: 'Instantly generate lists of highly targeted prospects across sectors.' },
            { icon: MessageSquare, title: 'Improve Outreach', desc: 'Use accurate, enriched data to personalize cold outreach effectively.' },
            { icon: Rocket, title: 'Scale Efficiently', desc: 'Empower your entire sales team with a limitless, high-quality pipeline.' }
          ].map((benefit, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, scale: 0.95 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className="text-center"
            >
              <div className="w-16 h-16 mx-auto rounded-full bg-slate-50 border border-slate-200 flex items-center justify-center mb-6 shadow-sm">
                <benefit.icon className="w-8 h-8 text-primary-600" />
              </div>
              <h3 className="font-semibold text-lg mb-3 text-primary-900">{benefit.title}</h3>
              <p className="text-slate-600 text-sm leading-relaxed">{benefit.desc}</p>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
''',

    'SocialProof.tsx': '''import { motion } from 'framer-motion';
import { ShieldCheck, Server, Lock } from 'lucide-react';

export default function SocialProof() {
  return (
    <section className="py-24 px-6 relative overflow-hidden bg-slate-50">
      <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-primary-500/5 rounded-full blur-[100px] opacity-50 pointer-events-none" />
      
      <div className="max-w-7xl mx-auto text-center relative z-10">
        <h2 className="text-3xl md:text-4xl font-bold mb-12 text-primary-900">The Standard for Modern Sales Teams.</h2>
        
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
              className="flex items-center gap-3 px-6 py-3 rounded-full bg-white border border-slate-200 shadow-sm"
            >
              <item.icon className="w-5 h-5 text-action-500" />
              <span className="text-sm font-semibold text-slate-700">{item.text}</span>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
''',

    'ContactSection.tsx': '''import { motion } from 'framer-motion';
import { Mail, MessageCircle } from 'lucide-react';

export default function ContactSection() {
  return (
    <section id="contact" className="py-24 px-6 border-t border-slate-200 bg-white">
      <div className="max-w-3xl mx-auto text-center">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
        >
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-primary-900">Let's Talk Growth.</h2>
          <p className="text-slate-600 text-lg mb-12">
            Ready to scale your pipeline or discuss a strategic partnership? My inbox is open.
          </p>
          
          <div className="flex flex-col sm:flex-row justify-center gap-6 mb-24">
            <a href="mailto:rishen@primesource.tech" className="flex items-center justify-center gap-3 px-6 py-4 rounded-xl bg-slate-50 border border-slate-200 hover:bg-slate-100 hover:border-slate-300 transition-colors shadow-sm text-slate-700">
              <Mail className="w-5 h-5 text-primary-600" />
              <span className="font-semibold">rishen@primesource.tech</span>
            </a>
            <a href="#" className="flex items-center justify-center gap-3 px-6 py-4 rounded-xl bg-slate-50 border border-slate-200 hover:bg-slate-100 hover:border-slate-300 transition-colors shadow-sm text-slate-700">
              <MessageCircle className="w-5 h-5 text-primary-600" />
              <span className="font-semibold">Connect on LinkedIn</span>
            </a>
          </div>

          <div className="p-12 rounded-3xl bg-slate-900 border border-slate-800 text-white shadow-xl relative overflow-hidden">
            <div className="absolute inset-0 bg-gradient-to-b from-primary-900/50 to-transparent opacity-50" />
            <div className="relative z-10">
              <h2 className="text-3xl md:text-5xl font-bold mb-6">Ready to find your <br/> next customer?</h2>
              <p className="text-slate-300 mb-8">Join the businesses scaling their revenue with Prime Source.</p>
              <a href="https://primesource.tech" className="inline-flex px-8 py-4 btn-luminescent rounded-full font-bold text-lg">
                View Pricing & Get Started
              </a>
            </div>
          </div>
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

print("Updated second batch of components")
