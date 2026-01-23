---
name: react-django-fullstack
description: Comprehensive React-Django fullstack development with Lenis smooth scrolling, Redis caching, animations, and modern UI/UX patterns. Use when building complete web applications with React frontend with smooth animations and interactions, Django REST API backend, Redis for caching and session management, Modern UI components with TailwindCSS and shadcn/ui, Real-time features and performance optimization
license: Complete terms in LICENSE.txt
---

# React-Django Fullstack Development

Build modern, performant fullstack applications with React frontend and Django backend, featuring smooth animations, Redis caching, and comprehensive UI/UX patterns.

## Quick Start

### Project Structure
```
my-project/
├── frontend/          # React + Vite + TypeScript
├── backend/           # Django REST API
├── redis/             # Redis configuration
└── docker-compose.yml # Development environment
```

### Initialize Project
```bash
# Create project structure
mkdir -p my-project/{frontend,backend,redis}
cd my-project

# Setup Docker environment
docker-compose up -d redis
```

## Frontend Development

### React Setup with Vite
```bash
cd frontend
npm create vite@latest . -- --template react-ts
npm install @tanstack/react-query axios framer-motion @studio-freight/lenis
npm install -D tailwindcss postcss autoprefixer @types/node
npx tailwindcss init -p
```

### Essential Dependencies
- **@studio-freight/lenis**: Smooth scrolling
- **framer-motion**: Animations
- **@tanstack/react-query**: Data fetching
- **axios**: HTTP client
- **tailwindcss**: Styling
- **lucide-react**: Icons

### Lenis Smooth Scrolling Setup
```typescript
// src/utils/lenis.ts
import Lenis from '@studio-freight/lenis'

export const lenis = new Lenis({
  duration: 1.2,
  easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
  direction: 'vertical',
  gestureDirection: 'vertical',
  smooth: true,
  mouseMultiplier: 1,
  smoothTouch: false,
  touchMultiplier: 2,
  infinite: false,
})

export function raf(time: number) {
  lenis.raf(time)
  requestAnimationFrame(raf)
}

requestAnimationFrame(raf)
```

### Animation Patterns
```typescript
// src/components/AnimatedComponent.tsx
import { motion } from 'framer-motion'
import { useInView } from 'framer-motion'
import { useRef, useEffect, useState } from 'react'

export const FadeInUp = ({ children, delay = 0 }: { children: React.ReactNode; delay?: number }) => {
  const ref = useRef(null)
  const isInView = useInView(ref, { once: true })
  
  return (
    <motion.div
      ref={ref}
      initial={{ opacity: 0, y: 30 }}
      animate={isInView ? { opacity: 1, y: 0 } : {}}
      transition={{ duration: 0.6, delay }}
    >
      {children}
    </motion.div>
  )
}

export const ScaleIn = ({ children }: { children: React.ReactNode }) => {
  const ref = useRef(null)
  const isInView = useInView(ref, { once: true })
  
  return (
    <motion.div
      ref={ref}
      initial={{ opacity: 0, scale: 0.9 }}
      animate={isInView ? { opacity: 1, scale: 1 } : {}}
      transition={{ duration: 0.5 }}
    >
      {children}
    </motion.div>
  )
}
```

### Modern UI Components
```typescript
// src/components/ui/Button.tsx
import { motion } from 'framer-motion'
import { Loader2 } from 'lucide-react'

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'outline'
  loading?: boolean
}

export const Button = ({ variant = 'primary', loading, children, ...props }: ButtonProps) => {
  const baseClasses = 'px-4 py-2 rounded-lg font-medium transition-all duration-200'
  const variants = {
    primary: 'bg-blue-600 text-white hover:bg-blue-700',
    secondary: 'bg-gray-200 text-gray-900 hover:bg-gray-300',
    outline: 'border-2 border-blue-600 text-blue-600 hover:bg-blue-50'
  }
  
  return (
    <motion.button
      className={`${baseClasses} ${variants[variant]}`}
      whileHover={{ scale: 1.02 }}
      whileTap={{ scale: 0.98 }}
      disabled={loading}
      {...props}
    >
      {loading && <Loader2 className="animate-spin mr-2 h-4 w-4" />}
      {children}
    </motion.button>
  )
}
```

### Data Fetching with React Query
```typescript
// src/hooks/useApi.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/api',
})

export const useGetData = <T>(endpoint: string, options = {}) => {
  return useQuery({
    queryKey: [endpoint],
    queryFn: () => api.get<T>(endpoint).then(res => res.data),
    ...options
  })
}

export const usePostData = <T, V>(endpoint: string) => {
  const queryClient = useQueryClient()
  
  return useMutation({
    mutationFn: (data: V) => api.post<T>(endpoint, data).then(res => res.data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [endpoint] })
    }
  })
}
```

## Backend Development

### Django Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install django djangorestframework redis celery django-cors-headers
pip install python-decouple django-environ
django-admin startproject api .
python manage.py startapp core
```

### Settings Configuration
```python
# api/settings.py
import os
from pathlib import Path
import environ

env = environ.Env()
environ.Env.read_env()

BASE_DIR = Path(__file__).resolve().parent.parent

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'core',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]

REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticated'],
    'DEFAULT_AUTHENTICATION_CLASSES': ['rest_framework.authentication.SessionAuthentication'],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20
}

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

# Redis Configuration
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': env('REDIS_URL', default='redis://127.0.0.1:6379/1'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# Session Configuration
SESSION_ENGINE = 'django.contrib.sessions.backends.cache'
SESSION_CACHE_ALIAS = 'default'
```

### API Views with Caching
```python
# core/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.core.cache import cache
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers
import json

class BaseViewSet(viewsets.ModelViewSet):
    def get_serializer_context(self):
        return {'request': self.request}
    
    @method_decorator(cache_page(60 * 15))  # 15 minutes cache
    @method_decorator(vary_on_headers('Authorization'))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

class DataViewSet(BaseViewSet):
    @action(detail=False, methods=['post'])
    def bulk_create(self, request):
        """Bulk create with Redis caching"""
        data = request.data
        cache_key = f'bulk_data_{hash(json.dumps(data))}'
        
        # Check cache first
        cached_result = cache.get(cache_key)
        if cached_result:
            return Response(cached_result)
        
        # Process data
        result = self.perform_bulk_create(data)
        
        # Cache result for 1 hour
        cache.set(cache_key, result, 60 * 60)
        
        return Response(result)
```

### Celery Tasks with Redis
```python
# core/tasks.py
from celery import Celery
from django.core.cache import cache
import time

app = Celery('api')

@app.task
def process_data_async(data_id):
    """Background processing with Redis"""
    cache_key = f'processing_{data_id}'
    cache.set(cache_key, {'status': 'processing', 'progress': 0}, timeout=3600)
    
    # Simulate processing
    for i in range(10):
        time.sleep(1)
        cache.set(cache_key, {'status': 'processing', 'progress': (i + 1) * 10}, timeout=3600)
    
    result = {'status': 'completed', 'data_id': data_id, 'result': 'processed'}
    cache.set(cache_key, result, timeout=3600)
    
    return result
```

## Redis Integration

### Caching Patterns
```python
# core/cache_utils.py
from django.core.cache import cache
import json
import hashlib

def cache_key_from_data(prefix, data):
    """Generate consistent cache key from data"""
    data_str = json.dumps(data, sort_keys=True)
    hash_obj = hashlib.md5(data_str.encode())
    return f"{prefix}_{hash_obj.hexdigest()}"

def smart_cache_get(key, factory_func, timeout=3600):
    """Get from cache or compute and cache"""
    result = cache.get(key)
    if result is None:
        result = factory_func()
        cache.set(key, result, timeout)
    return result

def invalidate_cache_pattern(pattern):
    """Invalidate cache keys matching pattern"""
    # Requires django-redis with delete_pattern
    cache.delete_pattern(pattern)
```

### Real-time Updates
```typescript
// Frontend WebSocket integration
// src/hooks/useWebSocket.ts
import { useEffect, useRef, useState } from 'react'

export const useWebSocket = (url: string) => {
  const [socket, setSocket] = useState<WebSocket | null>(null)
  const [lastMessage, setLastMessage] = useState<any>(null)
  
  useEffect(() => {
    const ws = new WebSocket(url)
    
    ws.onmessage = (event) => {
      setLastMessage(JSON.parse(event.data))
    }
    
    ws.onopen = () => setSocket(ws)
    
    return () => {
      ws.close()
    }
  }, [url])
  
  const sendMessage = (message: any) => {
    if (socket?.readyState === WebSocket.OPEN) {
      socket.send(JSON.stringify(message))
    }
  }
  
  return { lastMessage, sendMessage }
}
```

## Performance Optimization

### Frontend Optimization
```typescript
// src/utils/performance.ts
export const debounce = <T extends (...args: any[]) => any>(
  func: T,
  wait: number
): ((...args: Parameters<T>) => void) => {
  let timeout: NodeJS.Timeout
  return (...args: Parameters<T>) => {
    clearTimeout(timeout)
    timeout = setTimeout(() => func(...args), wait)
  }
}

export const throttle = <T extends (...args: any[]) => any>(
  func: T,
  limit: number
): ((...args: Parameters<T>) => void) => {
  let inThrottle: boolean
  return (...args: Parameters<T>) => {
    if (!inThrottle) {
      func(...args)
      inThrottle = true
      setTimeout(() => inThrottle = false, limit)
    }
  }
}

// Lazy loading with intersection observer
export const useLazyLoad = (ref: RefObject<HTMLElement>) => {
  const [isIntersecting, setIsIntersecting] = useState(false)
  
  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => setIsIntersecting(entry.isIntersecting),
      { threshold: 0.1 }
    )
    
    if (ref.current) {
      observer.observe(ref.current)
    }
    
    return () => observer.disconnect()
  }, [ref])
  
  return isIntersecting
}
```

### Backend Optimization
```python
# core/optimization.py
from django.core.cache import cache
from django.db import models
from django.db.models import Prefetch, Q
import time

def optimized_queryset(queryset, select_related=None, prefetch_related=None):
    """Apply common optimizations"""
    if select_related:
        queryset = queryset.select_related(*select_related)
    if prefetch_related:
        queryset = queryset.prefetch_related(*prefetch_related)
    return queryset

def cache_queryset(cache_key, queryset_func, timeout=300):
    """Cache queryset results"""
    result = cache.get(cache_key)
    if result is None:
        result = list(queryset_func())
        cache.set(cache_key, result, timeout)
    return result

class TimedQuery:
    """Measure query performance"""
    def __init__(self, description):
        self.description = description
    
    def __enter__(self):
        self.start = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = time.time() - self.start
        print(f"{self.description}: {duration:.3f}s")
```

## Testing Strategies

### Frontend Testing
```typescript
// src/components/__tests__/Button.test.tsx
import { render, screen, fireEvent } from '@testing-library/react'
import { Button } from '../ui/Button'

describe('Button Component', () => {
  test('renders correctly', () => {
    render(<Button>Click me</Button>)
    expect(screen.getByText('Click me')).toBeInTheDocument()
  })
  
  test('handles click events', () => {
    const handleClick = jest.fn()
    render(<Button onClick={handleClick}>Click me</Button>)
    
    fireEvent.click(screen.getByText('Click me'))
    expect(handleClick).toHaveBeenCalledTimes(1)
  })
})
```

### Backend Testing
```python
# core/tests.py
from django.test import TestCase, Client
from django.urls import reverse
from django.core.cache import cache
import json

class APITestCase(TestCase):
    def setUp(self):
        self.client = Client()
        cache.clear()
    
    def test_api_endpoint(self):
        response = self.client.get('/api/data/')
        self.assertEqual(response.status_code, 200)
    
    def test_caching_behavior(self):
        # First call
        response1 = self.client.get('/api/cached-data/')
        self.assertEqual(response1.status_code, 200)
        
        # Second call should be cached
        response2 = self.client.get('/api/cached-data/')
        self.assertEqual(response2.status_code, 200)
        self.assertEqual(response1.content, response2.content)
```

## Deployment

### Docker Configuration
```yaml
# docker-compose.yml
version: '3.8'
services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
  
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379/1
    volumes:
      - ./backend:/app
  
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    volumes:
      - ./frontend:/app
      - /app/node_modules

volumes:
  redis_data:
```

### Production Optimization
```python
# Production settings
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']

# Security
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Performance
USE_TZ = True
TIME_ZONE = 'UTC'

# Static files
STATIC_ROOT = '/var/www/static/'
MEDIA_ROOT = '/var/www/media/'
```

## Common Patterns

### Error Handling
```typescript
// src/utils/errorHandling.ts
export class APIError extends Error {
  constructor(
    message: string,
    public status: number,
    public data?: any
  ) {
    super(message)
    this.name = 'APIError'
  }
}

export const handleApiError = (error: any) => {
  if (error instanceof APIError) {
    return { message: error.message, status: error.status }
  }
  return { message: 'An unexpected error occurred', status: 500 }
}
```

### Form Handling
```typescript
// src/hooks/useForm.ts
import { useState } from 'react'

export const useForm = <T>(initialValues: T) => {
  const [values, setValues] = useState<T>(initialValues)
  const [errors, setErrors] = useState<Partial<Record<keyof T, string>>>({})
  
  const setValue = (name: keyof T, value: T[keyof T]) => {
    setValues(prev => ({ ...prev, [name]: value }))
    setErrors(prev => ({ ...prev, [name]: '' }))
  }
  
  const setError = (name: keyof T, error: string) => {
    setErrors(prev => ({ ...prev, [name]: error }))
  }
  
  const validate = (validation: (values: T) => Partial<Record<keyof T, string>>) => {
    const newErrors = validation(values)
    setErrors(newErrors)
    return Object.keys(newErrors).length === 0
  }
  
  return { values, errors, setValue, setError, validate }
}
```

This skill provides everything needed to build modern, performant React-Django applications with smooth animations, Redis caching, and comprehensive UI/UX patterns.