import { memo } from 'react'
import { motion } from 'framer-motion'
import { ArrowRight, Code, Palette, Zap, Star, Github, Linkedin, Mail } from 'lucide-react'
import { Link } from 'react-router-dom'
import { OptimizedMotion } from './ui/OptimizedMotion'

const LandingPage = () => {

  const skills = [
    { icon: Code, name: 'Full-Stack Development', color: 'from-blue-500 to-cyan-500' },
    { icon: Palette, name: 'UI/UX Design', color: 'from-purple-500 to-pink-500' },
    { icon: Zap, name: 'Performance Optimization', color: 'from-yellow-500 to-orange-500' },
  ]

  const stats = [
    { number: '50+', label: 'Projects Completed' },
    { number: '5+', label: 'Years Experience' },
    { number: '100%', label: 'Client Satisfaction' },
  ]

  return (
    <div className="pt-16">
      {/* Hero Section */}
      <section className="min-h-screen flex items-center justify-center px-4 hero-gradient">
        <OptimizedMotion className="max-w-6xl mx-auto text-center">
          <div className="mb-6">
            <div className="inline-flex items-center px-4 py-2 bg-blue-100 text-blue-700 rounded-full text-sm font-medium">
              <Star className="w-4 h-4 mr-2" />
              Available for freelance work
            </div>
          </div>

          <h1 className="text-5xl md:text-7xl font-bold mb-6 leading-tight">
            <span className="gradient-text">Crafting Digital</span>
            <br />
            <span className="text-gray-900">Experiences</span>
          </h1>

          <p className="text-xl md:text-2xl text-gray-600 mb-8 max-w-3xl mx-auto leading-relaxed">
            I'm a passionate full-stack developer who transforms ideas into elegant, 
            high-performance web applications that delight users and drive business growth.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-12">
            <Link
              to="/projects"
              className="btn-primary inline-flex items-center justify-center group"
            >
              View My Work
              <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </Link>
            <Link
              to="/contact"
              className="btn-secondary inline-flex items-center justify-center"
            >
              Get In Touch
            </Link>
          </div>

          <div className="flex justify-center space-x-6">
            <a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              className="p-3 bg-white rounded-full shadow-lg hover:shadow-xl transition-shadow"
            >
              <Github className="w-6 h-6 text-gray-700" />
            </a>
            <a
              href="https://linkedin.com"
              target="_blank"
              rel="noopener noreferrer"
              className="p-3 bg-white rounded-full shadow-lg hover:shadow-xl transition-shadow"
            >
              <Linkedin className="w-6 h-6 text-blue-600" />
            </a>
            <a
              href="mailto:contact@example.com"
              className="p-3 bg-white rounded-full shadow-lg hover:shadow-xl transition-shadow"
            >
              <Mail className="w-6 h-6 text-gray-700" />
            </a>
          </div>
        </OptimizedMotion>
      </section>

      {/* Skills Section */}
      <section className="py-20 px-4">
        <OptimizedMotion className="max-w-6xl mx-auto">
          <h2 className="text-4xl font-bold text-center mb-16 gradient-text">
            What I Do Best
          </h2>
          
          <div className="grid md:grid-cols-3 gap-8">
            {skills.map((skill, index) => (
              <OptimizedMotion
                key={skill.name}
                transition={{ duration: 0.5, delay: index * 0.1 }}
                className="card-hover bg-white p-8 rounded-2xl shadow-lg"
              >
                <div className={`w-16 h-16 bg-gradient-to-r ${skill.color} rounded-2xl flex items-center justify-center mb-6`}>
                  <skill.icon className="w-8 h-8 text-white" />
                </div>
                <h3 className="text-xl font-semibold mb-4">{skill.name}</h3>
                <p className="text-gray-600 leading-relaxed">
                  Creating exceptional digital experiences with cutting-edge technologies and innovative design solutions.
                </p>
              </OptimizedMotion>
            ))}
          </div>
        </OptimizedMotion>
      </section>

      {/* Stats Section */}
      <section className="py-20 px-4 bg-gradient-to-r from-blue-600 to-purple-600">
        <OptimizedMotion 
          className="max-w-6xl mx-auto"
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
        >
          <div className="grid md:grid-cols-3 gap-8 text-center">
            {stats.map((stat, index) => (
              <OptimizedMotion
                key={stat.label}
                transition={{ duration: 0.5, delay: index * 0.1 }}
                className="text-white"
              >
                <div className="text-5xl font-bold mb-2">{stat.number}</div>
                <div className="text-xl opacity-90">{stat.label}</div>
              </OptimizedMotion>
            ))}
          </div>
        </OptimizedMotion>
      </section>

      {/* CTA Section */}
      <section className="py-20 px-4">
        <OptimizedMotion className="max-w-4xl mx-auto text-center">
          <h2 className="text-4xl font-bold mb-6">
            Let's Build Something
            <span className="gradient-text"> Amazing Together</span>
          </h2>
          <p className="text-xl text-gray-600 mb-8">
            I'm always excited to work on new projects and collaborate with innovative teams.
          </p>
          <Link
            to="/contact"
            className="btn-primary inline-flex items-center justify-center group text-lg px-8 py-4"
          >
            Start a Conversation
            <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
          </Link>
        </OptimizedMotion>
      </section>
    </div>
  )
}

export default memo(LandingPage)
