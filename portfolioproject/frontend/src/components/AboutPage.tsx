import { motion } from 'framer-motion'
import { Calendar, MapPin, GraduationCap, Briefcase, Award, Code } from 'lucide-react'

const AboutPage = () => {
  // Mock data - this would come from your Django API
  const experiences = [
    {
      id: 1,
      company: 'Tech Innovations Inc.',
      position: 'Senior Full-Stack Developer',
      location: 'San Francisco, CA',
      start_date: '2022-01',
      current: true,
      description: 'Leading development of enterprise web applications and mentoring junior developers. Implemented microservices architecture that improved system performance by 40%.',
      technologies: ['React', 'Node.js', 'AWS', 'Docker']
    },
    {
      id: 2,
      company: 'Digital Solutions Ltd.',
      position: 'Full-Stack Developer',
      location: 'New York, NY',
      start_date: '2020-06',
      end_date: '2021-12',
      current: false,
      description: 'Developed and maintained multiple client projects using modern web technologies. Collaborated with design team to implement responsive and accessible user interfaces.',
      technologies: ['Vue.js', 'Python', 'PostgreSQL', 'Redis']
    }
  ]

  const education = [
    {
      id: 1,
      institution: 'University of Technology',
      degree: 'Bachelor of Science in Computer Science',
      field_of_study: 'Software Engineering',
      start_date: '2016-09',
      end_date: '2020-05',
      current: false,
      gpa: 3.8,
      description: 'Graduated Magna Cum Laude. Focus on software engineering, algorithms, and web development.'
    }
  ]

  const skills = [
    { name: 'JavaScript/TypeScript', level: 90, category: 'frontend' },
    { name: 'React/Vue.js', level: 85, category: 'frontend' },
    { name: 'Node.js/Python', level: 80, category: 'backend' },
    { name: 'PostgreSQL/MongoDB', level: 75, category: 'database' },
    { name: 'AWS/Docker', level: 70, category: 'devops' },
    { name: 'UI/UX Design', level: 65, category: 'design' }
  ]

  return (
    <div className="pt-24 px-4 pb-20">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="text-center mb-16"
        >
          <h1 className="text-4xl md:text-5xl font-bold mb-6">
            About <span className="gradient-text">Me</span>
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Passionate developer with a love for creating elegant solutions to complex problems.
          </p>
        </motion.div>

        {/* About Content */}
        <div className="grid lg:grid-cols-3 gap-12 mb-16">
          <motion.div
            initial={{ opacity: 0, x: -30 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6, delay: 0.1 }}
            className="lg:col-span-1"
          >
            <div className="bg-white p-8 rounded-2xl shadow-lg text-center">
              <div className="w-32 h-32 bg-gradient-to-br from-blue-400 to-purple-400 rounded-full mx-auto mb-6"></div>
              <h2 className="text-2xl font-bold mb-2">John Doe</h2>
              <p className="text-gray-600 mb-4">Senior Full-Stack Developer</p>
              <div className="flex justify-center space-x-4 text-sm text-gray-500">
                <div className="flex items-center">
                  <MapPin className="w-4 h-4 mr-1" />
                  San Francisco, CA
                </div>
              </div>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, x: 30 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="lg:col-span-2"
          >
            <div className="bg-white p-8 rounded-2xl shadow-lg">
              <h3 className="text-2xl font-bold mb-4">My Story</h3>
              <div className="space-y-4 text-gray-600 leading-relaxed">
                <p>
                  I'm a passionate full-stack developer with over 5 years of experience in building 
                  web applications that solve real-world problems. My journey in tech started with 
                  a curiosity about how things work on the internet, which evolved into a career 
                  focused on creating exceptional digital experiences.
                </p>
                <p>
                  I specialize in modern JavaScript frameworks, cloud architecture, and creating 
                  scalable solutions that can handle millions of users. I believe in writing clean, 
                  maintainable code and staying up-to-date with the latest industry trends and best practices.
                </p>
                <p>
                  When I'm not coding, you can find me contributing to open-source projects, writing 
                  technical blog posts, or exploring new technologies to expand my skill set.
                </p>
              </div>
            </div>
          </motion.div>
        </div>

        {/* Experience Section */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.3 }}
          className="mb-16"
        >
          <h2 className="text-3xl font-bold mb-8 text-center">
            <Briefcase className="inline-block w-8 h-8 mr-2 text-blue-600" />
            Experience
          </h2>
          <div className="space-y-6">
            {experiences.map((exp, index) => (
              <motion.div
                key={exp.id}
                initial={{ opacity: 0, x: -30 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.6, delay: 0.4 + index * 0.1 }}
                className="bg-white p-6 rounded-2xl shadow-lg card-hover"
              >
                <div className="flex flex-wrap items-start justify-between mb-4">
                  <div>
                    <h3 className="text-xl font-semibold">{exp.position}</h3>
                    <p className="text-blue-600 font-medium">{exp.company}</p>
                  </div>
                  <div className="text-right text-sm text-gray-500">
                    <div className="flex items-center">
                      <Calendar className="w-4 h-4 mr-1" />
                      {exp.start_date} - {exp.current ? 'Present' : exp.end_date}
                    </div>
                    <div className="flex items-center mt-1">
                      <MapPin className="w-4 h-4 mr-1" />
                      {exp.location}
                    </div>
                  </div>
                </div>
                <p className="text-gray-600 mb-4">{exp.description}</p>
                <div className="flex flex-wrap gap-2">
                  {exp.technologies.map((tech) => (
                    <span
                      key={tech}
                      className="px-3 py-1 bg-blue-100 text-blue-700 rounded-full text-sm"
                    >
                      {tech}
                    </span>
                  ))}
                </div>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Education Section */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.5 }}
          className="mb-16"
        >
          <h2 className="text-3xl font-bold mb-8 text-center">
            <GraduationCap className="inline-block w-8 h-8 mr-2 text-purple-600" />
            Education
          </h2>
          <div className="space-y-6">
            {education.map((edu, index) => (
              <motion.div
                key={edu.id}
                initial={{ opacity: 0, x: -30 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.6, delay: 0.6 + index * 0.1 }}
                className="bg-white p-6 rounded-2xl shadow-lg card-hover"
              >
                <div className="flex flex-wrap items-start justify-between mb-4">
                  <div>
                    <h3 className="text-xl font-semibold">{edu.degree}</h3>
                    <p className="text-purple-600 font-medium">{edu.institution}</p>
                    <p className="text-gray-600">{edu.field_of_study}</p>
                  </div>
                  <div className="text-right text-sm text-gray-500">
                    <div className="flex items-center">
                      <Calendar className="w-4 h-4 mr-1" />
                      {edu.start_date} - {edu.end_date}
                    </div>
                    {edu.gpa && (
                      <div className="mt-1">
                        <Award className="inline-block w-4 h-4 mr-1" />
                        GPA: {edu.gpa}
                      </div>
                    )}
                  </div>
                </div>
                <p className="text-gray-600">{edu.description}</p>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Skills Section */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.7 }}
        >
          <h2 className="text-3xl font-bold mb-8 text-center">
            <Code className="inline-block w-8 h-8 mr-2 text-green-600" />
            Skills
          </h2>
          <div className="bg-white p-8 rounded-2xl shadow-lg">
            <div className="grid md:grid-cols-2 gap-6">
              {skills.map((skill, index) => (
                <motion.div
                  key={skill.name}
                  initial={{ opacity: 0, x: -30 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ duration: 0.6, delay: 0.8 + index * 0.05 }}
                >
                  <div className="mb-2">
                    <div className="flex justify-between items-center mb-1">
                      <span className="font-medium">{skill.name}</span>
                      <span className="text-sm text-gray-500">{skill.level}%</span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <motion.div
                        initial={{ width: 0 }}
                        animate={{ width: `${skill.level}%` }}
                        transition={{ duration: 1, delay: 1 + index * 0.05 }}
                        className="bg-gradient-to-r from-blue-600 to-purple-600 h-2 rounded-full"
                      />
                    </div>
                  </div>
                </motion.div>
              ))}
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  )
}

export default AboutPage
