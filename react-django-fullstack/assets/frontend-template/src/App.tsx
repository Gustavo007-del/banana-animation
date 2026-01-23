import { motion } from 'framer-motion'
import { lenis, raf } from './utils/lenis'
import { Button } from './components/ui/Button'
import { FadeInUp, ScaleIn } from './components/AnimatedComponent'
import { useGetData } from './hooks/useApi'
import './App.css'

function App() {
  const { data: users, isLoading, error } = useGetData<User[]>('/users/')

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Hero Section */}
      <section className="px-6 py-20 text-center">
        <FadeInUp>
          <h1 className="text-5xl font-bold text-gray-900 mb-6">
            React Django Fullstack
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            Modern web applications with smooth animations, Redis caching, and beautiful UI
          </p>
          <div className="flex gap-4 justify-center">
            <Button variant="primary">Get Started</Button>
            <Button variant="outline">Learn More</Button>
          </div>
        </FadeInUp>
      </section>

      {/* Features Section */}
      <section className="py-20 px-6">
        <div className="max-w-6xl mx-auto">
          <FadeInUp delay={0.2}>
            <h2 className="text-3xl font-bold text-center mb-12">Features</h2>
          </FadeInUp>
          
          <div className="grid md:grid-cols-3 gap-8">
            {features.map((feature, index) => (
              <ScaleIn key={feature.title}>
                <motion.div 
                  className="bg-white p-8 rounded-xl shadow-lg hover:shadow-xl transition-shadow"
                  whileHover={{ y: -4 }}
                >
                  <div className="text-4xl mb-4">{feature.icon}</div>
                  <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
                  <p className="text-gray-600">{feature.description}</p>
                </motion.div>
              </ScaleIn>
            ))}
          </div>
        </div>
      </section>

      {/* Data Section */}
      <section className="py-20 px-6 bg-white">
        <div className="max-w-4xl mx-auto">
          <FadeInUp>
            <h2 className="text-3xl font-bold text-center mb-12">Live Data</h2>
          </FadeInUp>
          
          {isLoading && (
            <div className="text-center py-8">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
            </div>
          )}
          
          {error && (
            <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded">
              Error loading data: {error.message}
            </div>
          )}
          
          {users && (
            <div className="grid gap-4">
              {users.map((user, index) => (
                <FadeInUp key={user.id} delay={index * 0.1}>
                  <motion.div 
                    className="bg-gray-50 p-6 rounded-lg"
                    whileHover={{ scale: 1.02 }}
                  >
                    <h3 className="font-semibold text-lg">{user.name}</h3>
                    <p className="text-gray-600">{user.email}</p>
                  </motion.div>
                </FadeInUp>
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  )
}

const features = [
  {
    icon: '⚡',
    title: 'Lightning Fast',
    description: 'Redis caching and optimized queries for blazing performance'
  },
  {
    icon: '🎨',
    title: 'Beautiful UI',
    description: 'Modern animations with Framer Motion and Tailwind CSS'
  },
  {
    icon: '🔧',
    title: 'Developer Friendly',
    description: 'TypeScript, React Query, and comprehensive tooling'
  }
]

interface User {
  id: number
  name: string
  email: string
}

export default App
