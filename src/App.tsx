import Navbar from './components/Navbar';
import HeroSection from './components/HeroSection';
import FounderIntroduction from './components/FounderIntroduction';
import Features from './components/Features';
import Benefits from './components/Benefits';
import SocialProof from './components/SocialProof';
import ContactSection from './components/ContactSection';

function App() {
  return (
    <div className="min-h-screen bg-[#050505] text-white">
      <Navbar />
      <HeroSection />
      <FounderIntroduction />
      <Features />
      <Benefits />
      <SocialProof />
      <ContactSection />
      
      <footer className="py-8 text-center text-sm text-gray-600 border-t border-white/5">
        © {new Date().getFullYear()} Prime Source. All rights reserved.
      </footer>
    </div>
  );
}

export default App;
