#!/bin/bash

# React-Django Fullstack Project Setup Script
# This script creates a complete project structure with all dependencies

set -e

PROJECT_NAME=${1:-"my-fullstack-app"}
echo "🚀 Setting up React-Django fullstack project: $PROJECT_NAME"

# Create project structure
mkdir -p "$PROJECT_NAME"/{frontend,backend,redis,docs}
cd "$PROJECT_NAME"

echo "📦 Setting up frontend..."
cd frontend

# Initialize React with Vite
npm create vite@latest . -- --template react-ts
npm install

# Install core dependencies
npm install @tanstack/react-query axios framer-motion @studio-freight/lenis
npm install tailwindcss postcss autoprefixer lucide-react clsx tailwind-merge
npm install -D @types/node

# Initialize Tailwind
npx tailwindcss init -p

echo "🐍 Setting up backend..."
cd ../backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment (handle different OS)
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install Python dependencies
pip install django djangorestframework redis celery django-cors-headers
pip install django-redis python-decouple django-environ djangorestframework-simplejwt
pip install -r requirements.txt

# Create Django project
django-admin startproject api .
python manage.py startapp core
python manage.py startapp users

echo "🐳 Creating Docker configuration..."
cd ..

# Create docker-compose.yml
cat > docker-compose.yml << 'EOF'
version: '3.8'
services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes
  
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379/1
      - DEBUG=True
    volumes:
      - ./backend:/app
    command: python manage.py runserver 0.0.0.0:8000
  
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    volumes:
      - ./frontend:/app
      - /app/node_modules
    command: npm run dev

volumes:
  redis_data:
EOF

# Create backend Dockerfile
cat > backend/Dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
EOF

# Create frontend Dockerfile
cat > frontend/Dockerfile << 'EOF'
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .

EXPOSE 3000
EOF

# Create environment files
cat > backend/.env << 'EOF'
DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production
REDIS_URL=redis://redis:6379/1
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
EOF

cat > frontend/.env << 'EOF'
VITE_API_URL=http://localhost:8000/api
VITE_WS_URL=ws://localhost:8000/ws
EOF

echo "🔧 Configuring backend..."
cd backend

# Create requirements.txt
cat > requirements.txt << 'EOF'
django>=4.2.0
djangorestframework>=3.14.0
redis>=4.5.0
celery>=5.3.0
django-cors-headers>=4.0.0
django-redis>=5.2.0
python-decouple>=3.8
django-environ>=0.10.0
djangorestframework-simplejwt>=5.2.0
EOF

# Run initial migrations
python manage.py migrate

echo "✨ Project setup complete!"
echo ""
echo "🎯 Next steps:"
echo "1. cd $PROJECT_NAME"
echo "2. docker-compose up -d"
echo "3. Frontend: http://localhost:3000"
echo "4. Backend API: http://localhost:8000/api"
echo "5. Django Admin: http://localhost:8000/admin"
echo ""
echo "📚 Development commands:"
echo "- Frontend dev: cd frontend && npm run dev"
echo "- Backend dev: cd backend && python manage.py runserver"
echo "- Redis: docker-compose exec redis redis-cli"
