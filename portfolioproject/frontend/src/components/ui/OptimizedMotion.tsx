import { memo } from 'react'
import { motion } from 'framer-motion'

interface OptimizedMotionProps {
  children: React.ReactNode
  initial?: any
  animate?: any
  transition?: any
  whileInView?: any
  viewport?: any
  className?: string
}

// Memoized motion component to prevent unnecessary re-renders
export const OptimizedMotion = memo<OptimizedMotionProps>(({
  children,
  initial = { opacity: 0, y: 20 },
  animate = { opacity: 1, y: 0 },
  transition = { duration: 0.5, ease: [0.25, 0.46, 0.45, 0.94] },
  whileInView,
  viewport = { once: true, margin: "-100px" },
  className
}) => {
  return (
    <motion.div
      initial={initial}
      animate={animate}
      transition={transition}
      whileInView={whileInView}
      viewport={viewport}
      className={className}
    >
      {children}
    </motion.div>
  )
})

OptimizedMotion.displayName = 'OptimizedMotion'
