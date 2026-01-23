# Portfolio Project

A modern, full-stack portfolio application built with Django REST API backend and React frontend, featuring smooth animations, Redis caching, and a beautiful storytelling design.

## 🚀 Features

### Backend (Django)
- **REST API** with Django REST Framework
- **Redis Caching** for performance optimization
- **CORS Support** for frontend integration
- **Modular Apps**: Core, Projects, Blog, Contact
- **Image Uploads** with Pillow
- **Database Models** for portfolio content
- **API Endpoints** for all portfolio data

### Frontend (React + TypeScript)
- **Modern UI** with TailwindCSS
- **Smooth Animations** with Framer Motion
- **Lenis Smooth Scrolling**
- **React Query** for data fetching
- **React Router** for navigation
- **Responsive Design**
- **Component Architecture**

### Design & UX
- **Storytelling Landing Page** with hero sections
- **Beautiful Animations** and micro-interactions
- **Modern Typography** with Inter font
- **Gradient Effects** and glass morphism
- **Mobile-First** responsive design
- **Accessibility** considerations

## 📁 Project Structure

```
portfolioproject/
├── backend/                 # Django REST API
│   ├── core/               # Profile, Skills, Experience, Education
│   ├── projects/           # Portfolio projects
│   ├── blog/              # Blog posts and categories
│   ├── contact/           # Contact messages and social links
│   └── portfolioproject/   # Django settings and URLs
├── frontend/               # React + TypeScript frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── hooks/        # Custom hooks
│   │   ├── utils/        # Utility functions
│   │   └── styles/       # CSS and Tailwind
│   └── public/           # Static assets
├── docker-compose.yml     # Docker configuration
├── Dockerfile            # Backend Dockerfile
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🛠️ Tech Stack

### Backend
- **Django 4.2** - Web framework
- **Django REST Framework** - API framework
- **Redis** - Caching and session storage
- **PostgreSQL/SQLite** - Database
- **Pillow** - Image processing
- **Celery** - Background tasks (optional)

### Frontend
- **React 19** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool
- **TailwindCSS** - Styling
- **Framer Motion** - Animations
- **Lenis** - Smooth scrolling
- **React Query** - Data fetching
- **Lucide React** - Icons

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container setup
- **GitHub Actions** - CI/CD (optional)

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- Redis (optional, for caching)

### Backend Setup

1. **Clone and navigate to project**
   ```bash
   git clone <repository-url>
   cd portfolioproject
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start Django server**
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```

### Docker Setup

1. **Build and start all services**
   ```bash
   docker-compose up -d
   ```

2. **View logs**
   ```bash
   docker-compose logs -f
   ```

3. **Stop services**
   ```bash
   docker-compose down
   ```

## 📖 API Documentation

### Base URL
- Development: `http://localhost:8000/api/`
- Production: `https://yourdomain.com/api/`

### Endpoints

#### Core App
- `GET /api/core/profiles/` - Get profile information
- `GET /api/core/skills/` - Get skills with categories
- `GET /api/core/experiences/` - Get work experience
- `GET /api/core/education/` - Get education background

#### Projects App
- `GET /api/projects/projects/` - Get all projects
- `GET /api/projects/projects/featured/` - Get featured projects
- `GET /api/projects/project-images/` - Get project images
- `GET /api/projects/project-tags/` - Get project tags

#### Blog App
- `GET /api/blog/posts/` - Get blog posts
- `GET /api/blog/categories/` - Get blog categories
- `GET /api/blog/tags/` - Get blog tags

#### Contact App
- `POST /api/contact/messages/` - Send contact message
- `GET /api/contact/social-links/` - Get social media links

## 🎨 Customization

### Adding Your Content

1. **Profile Information**
   - Access Django admin: `http://localhost:8000/admin/`
   - Create Profile, Skills, Experience, and Education entries

2. **Projects**
   - Add projects with images, technologies, and links
   - Mark featured projects for homepage display

3. **Styling**
   - Modify `tailwind.config.js` for theme customization
   - Update colors and fonts in `src/index.css`

### Environment Variables

Key environment variables in `.env`:

```bash
# Django Settings
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Redis (optional)
REDIS_URL=redis://127.0.0.1:6379/1

# CORS (for frontend)
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

## 🚀 Deployment

### Production Checklist

1. **Security**
   - Set `DEBUG=False`
   - Use strong `SECRET_KEY`
   - Configure `ALLOWED_HOSTS`
   - Set up HTTPS

2. **Database**
   - Use PostgreSQL instead of SQLite
   - Configure database backups

3. **Static Files**
   - Configure `STATIC_ROOT` and `MEDIA_ROOT`
   - Use AWS S3 or similar for file storage

4. **Performance**
   - Enable Redis caching
   - Configure CDN for static assets
   - Set up monitoring

### Docker Production

1. **Build production images**
   ```bash
   docker-compose -f docker-compose.prod.yml build
   ```

2. **Run production containers**
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **React Router** for navigation
- **Framer Motion** for animations
- **TailwindCSS** for styling
- **Django REST Framework** for API
- **Lenis** for smooth scrolling

## 📞 Support

For questions or support:
- Create an issue on GitHub
- Email: your-email@example.com
- Visit: https://yourportfolio.com

---

Built with ❤️ using modern web technologies
