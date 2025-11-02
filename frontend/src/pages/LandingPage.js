import React from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Button } from '../components/ui/button';
import { Wand2, Image, FileText, FileType, Calculator, Zap, Shield, Globe, ChevronRight } from 'lucide-react';

const LandingPage = () => {
  const navigate = useNavigate();

  const features = [
    {
      icon: <FileType className="w-8 h-8" />,
      title: "Universal File Converter",
      description: "Convert between 2000+ file formats - documents, images, videos, audio, and more",
      link: "/converter"
    },
    {
      icon: <Calculator className="w-8 h-8" />,
      title: "100+ Calculators",
      description: "Financial, Health, Academic, Engineering, Chemistry calculators - all working and ready",
      link: "/calculators"
    },
    {
      icon: <Image className="w-8 h-8" />,
      title: "Image Tools",
      description: "AI-powered image generation, background removal, and enhancement"
    },
    {
      icon: <FileText className="w-8 h-8" />,
      title: "Document Tools",
      description: "PDF merge, split, compress, and OCR text extraction"
    },
    {
      icon: <Wand2 className="w-8 h-8" />,
      title: "AI Tools",
      description: "Chat with advanced AI models, text generation, and more"
    }
  ];

  const stats = [
    { value: "2000+", label: "AI Tools" },
    { value: "50K+", label: "Active Users" },
    { value: "1M+", label: "Files Processed" },
    { value: "99.9%", label: "Uptime" }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-50 via-white to-slate-50">
      {/* Header */}
      <header className="sticky top-0 z-50 glass-dark">
        <nav className="container mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-600 rounded-xl flex items-center justify-center">
              <Zap className="w-6 h-6 text-white" />
            </div>
            <span className="text-2xl font-bold text-gray-900" data-testid="logo-text">ToolHub AI</span>
          </div>
          
          <div className="hidden md:flex items-center space-x-8">
            <a href="#features" className="text-gray-600 hover:text-gray-900 transition-colors">Features</a>
            <a href="#pricing" className="text-gray-600 hover:text-gray-900 transition-colors">Pricing</a>
            <a href="#about" className="text-gray-600 hover:text-gray-900 transition-colors">About</a>
          </div>

          <div className="flex items-center space-x-4">
            <Button 
              variant="ghost" 
              onClick={() => navigate('/tools/all')} 
              data-testid="explore-tools-btn"
              className="text-gray-700 hover:text-gray-900"
            >
              Explore Tools
            </Button>
            <Button 
              variant="ghost" 
              onClick={() => navigate('/calculator')} 
              data-testid="calculator-btn"
              className="text-gray-700 hover:text-gray-900"
            >
              Calculator
            </Button>
            <Button 
              variant="ghost" 
              onClick={() => navigate('/admin')} 
              data-testid="admin-btn"
              className="text-gray-700 hover:text-gray-900"
            >
              Admin
            </Button>
            <Button 
              variant="ghost" 
              onClick={() => navigate('/auth')} 
              data-testid="login-btn"
              className="text-gray-700 hover:text-gray-900"
            >
              Login
            </Button>
            <Button 
              onClick={() => navigate('/auth')} 
              data-testid="signup-btn"
              className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 text-white px-6 py-2 rounded-lg transition-all duration-300"
            >
              Sign up
            </Button>
          </div>
        </nav>
      </header>

      {/* Hero Section */}
      <section className="container mx-auto px-6 py-20 lg:py-32">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.8 }}
          >
            <h1 className="text-5xl sm:text-6xl lg:text-7xl font-bold text-gray-900 leading-tight mb-6" data-testid="hero-title">
              All in One
              <br />
              <span className="gradient-text">AI ToolHub</span>
            </h1>
            <p className="text-lg sm:text-xl text-gray-600 mb-8 leading-relaxed">
              Unlock the power of AI to streamline your workflows and enhance your productivity.
            </p>
            <Button 
              size="lg" 
              onClick={() => navigate('/auth')} 
              data-testid="get-started-btn"
              className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 text-white px-8 py-6 text-lg rounded-lg transition-all duration-300 group"
            >
              Get Started
              <ChevronRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </Button>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="relative"
          >
            <div className="relative w-full aspect-square">
              <div className="absolute inset-0 bg-gradient-to-br from-blue-100 via-purple-100 to-pink-100 rounded-3xl transform rotate-6"></div>
              <div className="absolute inset-0 bg-gradient-to-br from-blue-500 to-purple-600 rounded-3xl flex items-center justify-center transform -rotate-3">
                <div className="text-center text-white p-8">
                  <Wand2 className="w-32 h-32 mx-auto mb-4 animate-float" />
                  <p className="text-2xl font-semibold">2000+ AI Tools</p>
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="bg-gradient-to-r from-blue-500 to-purple-600 py-16">
        <div className="container mx-auto px-6">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-8">
            {stats.map((stat, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.5, delay: index * 0.1 }}
                className="text-center"
              >
                <h3 className="text-4xl lg:text-5xl font-bold text-white mb-2">{stat.value}</h3>
                <p className="text-blue-100">{stat.label}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="container mx-auto px-6 py-20">
        <div className="text-center mb-16">
          <h2 className="text-4xl sm:text-5xl font-bold text-gray-900 mb-4">What's included</h2>
          <p className="text-xl text-gray-600">Everything you need to supercharge your workflow</p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: index * 0.1 }}
              className={`card-hover bg-white p-8 rounded-2xl border border-gray-200 shadow-sm ${feature.link ? 'cursor-pointer hover:border-purple-500 transition-all' : ''}`}
              data-testid={`feature-card-${index}`}
              onClick={() => feature.link && navigate(feature.link)}
            >
              <div className="w-16 h-16 bg-gradient-to-br from-blue-100 to-purple-100 rounded-xl flex items-center justify-center mb-4 text-blue-600">
                {feature.icon}
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">{feature.title}</h3>
              <p className="text-gray-600">{feature.description}</p>
              {feature.link && (
                <div className="mt-4 flex items-center text-purple-600 font-semibold">
                  Try Now <ChevronRight className="w-5 h-5 ml-1" />
                </div>
              )}
            </motion.div>
          ))}
        </div>
      </section>

      {/* Pricing Teaser */}
      <section id="pricing" className="bg-gradient-to-b from-gray-50 to-white py-20">
        <div className="container mx-auto px-6">
          <div className="text-center mb-12">
            <h2 className="text-4xl sm:text-5xl font-bold text-gray-900 mb-4">Choose your plan</h2>
            <p className="text-xl text-gray-600">Select a plan that fits your needs and unlock advanced features</p>
          </div>
          
          <div className="flex justify-center">
            <Button 
              size="lg" 
              onClick={() => navigate('/pricing')} 
              data-testid="view-pricing-btn"
              className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 text-white px-8 py-6 text-lg rounded-lg"
            >
              View Pricing Plans
            </Button>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-6 py-20">
        <div className="bg-gradient-to-r from-blue-500 to-purple-600 rounded-3xl p-12 lg:p-20 text-center">
          <h2 className="text-4xl sm:text-5xl font-bold text-white mb-6">Ready to get started?</h2>
          <p className="text-xl text-blue-100 mb-8">Join thousands of users already using ToolHub AI</p>
          <Button 
            size="lg" 
            onClick={() => navigate('/auth')} 
            data-testid="cta-get-started-btn"
            className="bg-white text-blue-600 hover:bg-gray-100 px-8 py-6 text-lg rounded-lg"
          >
            Start Free Trial
          </Button>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-12">
        <div className="container mx-auto px-6">
          <div className="grid md:grid-cols-3 gap-8">
            <div>
              <div className="flex items-center space-x-2 mb-4">
                <Zap className="w-6 h-6" />
                <span className="text-xl font-bold">ToolHub AI</span>
              </div>
              <p className="text-gray-400">Your all-in-one AI productivity platform</p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Quick Links</h4>
              <div className="space-y-2">
                <a href="#" className="block text-gray-400 hover:text-white transition-colors">About Us</a>
                <a href="#" className="block text-gray-400 hover:text-white transition-colors">Privacy Policy</a>
                <a href="#" className="block text-gray-400 hover:text-white transition-colors">Terms of Service</a>
              </div>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Contact</h4>
              <p className="text-gray-400">support@toolhubai.com</p>
            </div>
          </div>
          <div className="border-t border-gray-800 mt-8 pt-8 text-center text-gray-400">
            <p>&copy; 2025 ToolHub AI. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default LandingPage;