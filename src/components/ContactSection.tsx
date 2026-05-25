import { motion } from 'framer-motion';


export default function ContactSection() {
  return (
    <section id="contact" className="py-24 md:py-32 px-6 border-t border-white/5 bg-[#0a0a0a]">
      <div className="max-w-4xl mx-auto text-center">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
        >
          <h2 className="text-4xl md:text-5xl font-bold mb-6 text-white">Let's Talk Growth.</h2>
          <p className="text-gray-400 text-lg mb-12">
            Ready to scale your pipeline or discuss a strategic partnership? My inbox is open.
          </p>
          
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 max-w-2xl mx-auto mb-24">
            <a href="mailto:info@primesource.tech" className="flex items-center justify-center gap-3 px-6 py-24 md:py-32 rounded-xl bg-white/5 border border-white/10 hover:bg-white/10 hover:border-white/20 transition-colors shadow-sm text-white group">
              <svg viewBox="0 0 24 24" className="w-6 h-6 group-hover:scale-110 transition-transform" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" xmlns="http://www.w3.org/2000/svg">
                <rect width="20" height="16" x="2" y="4" rx="2" fill="#0078d4" stroke="#0078d4" />
                <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" stroke="#FFFFFF" />
              </svg>
              <span className="font-semibold">info@primesource.tech</span>
            </a>
            
            <a href="https://www.linkedin.com/in/rishengangen" target="_blank" rel="noopener noreferrer" className="flex items-center justify-center gap-3 px-6 py-24 md:py-32 rounded-xl bg-white/5 border border-white/10 hover:bg-white/10 hover:border-white/20 transition-colors shadow-sm text-white group">
              <svg viewBox="0 0 24 24" className="w-6 h-6 group-hover:scale-110 transition-transform" xmlns="http://www.w3.org/2000/svg">
                <path fill="#0A66C2" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>
              </svg>
              <span className="font-semibold">LinkedIn</span>
            </a>

            <a href="https://wa.me/27682928882" target="_blank" rel="noopener noreferrer" className="flex items-center justify-center gap-3 px-6 py-24 md:py-32 rounded-xl bg-white/5 border border-white/10 hover:bg-white/10 hover:border-white/20 transition-colors shadow-sm text-white group">
              <svg viewBox="0 0 24 24" className="w-6 h-6 group-hover:scale-110 transition-transform" xmlns="http://www.w3.org/2000/svg">
                <path fill="#25D366" d="M19.05 4.91A9.816 9.816 0 0 0 12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.85-7.01zm-7.01 15.24c-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.264 8.264 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.24-8.24 2.2 0 4.27.86 5.82 2.42a8.183 8.183 0 0 1 2.41 5.83c.02 4.54-3.68 8.23-8.22 8.23zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.12-.17.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43s.17-.25.25-.41c.08-.17.04-.31-.02-.43s-.56-1.34-.76-1.84c-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18s-.22-.16-.47-.28z"/>
              </svg>
              <span className="font-semibold">WhatsApp</span>
            </a>

            <a href="https://www.tiktok.com/@primesource64" target="_blank" rel="noopener noreferrer" className="flex items-center justify-center gap-3 px-6 py-24 md:py-32 rounded-xl bg-white/5 border border-white/10 hover:bg-white/10 hover:border-white/20 transition-colors shadow-sm text-white group">
              <svg viewBox="0 0 24 24" className="w-6 h-6 group-hover:scale-110 transition-transform drop-shadow-[2px_2px_0_#FF004F] drop-shadow-[-2px_-2px_0_#21F3ED]" xmlns="http://www.w3.org/2000/svg">
                <path fill="#ffffff" d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 0 1-5.2 1.74 2.89 2.89 0 0 1 2.31-4.64 2.93 2.93 0 0 1 .88.13V9.4a6.84 6.84 0 0 0-1-.05A6.33 6.33 0 0 0 5 15.71a6.34 6.34 0 0 0 10.86 4.43v-7a8.16 8.16 0 0 0 4.77 1.52v-3.4a4.85 4.85 0 0 1-1-.1z"/>
              </svg>
              <span className="font-semibold">TikTok (@primesource64)</span>
            </a>
          </div>

          <div className="p-12 rounded-3xl bg-gradient-to-b from-primary-900/40 to-transparent border border-primary-500/20 text-white shadow-xl relative overflow-hidden">
            <div className="relative z-10">
              <h2 className="text-3xl md:text-5xl font-bold mb-6">Ready to find your <br/> next customer?</h2>
              <p className="text-gray-300 mb-8">Join the businesses scaling their revenue with Prime Source.</p>
              <a href="https://primesource.tech" className="inline-flex px-8 py-24 md:py-32 btn-luminescent rounded-full font-bold text-lg">
                View Pricing & Get Started
              </a>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
