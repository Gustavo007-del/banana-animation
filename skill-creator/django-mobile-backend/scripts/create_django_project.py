#!/usr/bin/env python3
"""
Create Django project optimized for mobile app backend
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run command and handle errors"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error running command: {cmd}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"Exception running command: {cmd}")
        print(f"Error: {str(e)}")
        return False

def create_django_project(project_name, base_dir="."):
    """Create Django project with mobile-optimized settings"""
    
    project_path = Path(base_dir) / project_name
    
    # Create Django project
    if not run_command(f"django-admin startproject {project_name}"):
        return False
    
    # Create requirements.txt
    requirements = """Django>=4.2.0
djangorestframework>=3.14.0
django-cors-headers>=4.0.0
djangorestframework-simplejwt>=5.2.0
Pillow>=10.0.0
python-decouple>=3.8
psycopg2-binary>=2.9.0
celery>=5.3.0
redis>=4.5.0
"""
    
    with open(project_path / "requirements.txt", "w") as f:
        f.write(requirements)
    
    # Update settings.py for mobile API
    settings_path = project_path / project_name / "settings.py"
    
    mobile_settings = '''
# Mobile API optimized settings
INSTALLED_APPS += [
    'rest_framework',
    'corsheaders',
    'rest_framework.authtoken',
    'rest_framework_simplejwt',
]

MIDDLEWARE += [
    'corsheaders.middleware.CorsMiddleware',
]

# CORS settings for mobile apps
CORS_ALLOWED_ORIGINS = [
    "http://localhost:19006",  # Expo Go
    "http://127.0.0.1:19006",
    "exp://192.168.1.*:19000",  # Local network Expo
]

CORS_ALLOW_CREDENTIALS = True

# REST Framework settings
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}

# JWT settings
from datetime import timedelta
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
}

# Mobile media settings
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Security settings for mobile
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
'''
    
    with open(settings_path, "a") as f:
        f.write(mobile_settings)
    
    # Create mobile app template
    app_template = f"""
# Mobile API app for {project_name}
from rest_framework import serializers, viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.db import models

# Example Models
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True)
    device_token = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{{self.user.username}} Profile"

# Serializers
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'phone_number', 'device_token', 'created_at']

# ViewSets
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def login(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = authenticate(username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({{
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': UserSerializer(user).data
            }})
        return Response({{'error': 'Invalid credentials'}}, status=status.HTTP_401_UNAUTHORIZED)
    
    @action(detail=False, methods=['post'])
    def register(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        email = request.data.get('email', '')
        
        if User.objects.filter(username=username).exists():
            return Response({{'error': 'Username already exists'}}, status=status.HTTP_400_BAD_REQUEST)
        
        user = User.objects.create_user(username=username, password=password, email=email)
        refresh = RefreshToken.for_user(user)
        
        return Response({{
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': UserSerializer(user).data
        }})

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return UserProfile.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
"""
    
    with open(project_path / "mobile_app_template.py", "w") as f:
        f.write(app_template)
    
    # Create URLs template
    urls_template = f"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

# Import your views here
# from .views import UserViewSet, UserProfileViewSet

router = DefaultRouter()
# router.register(r'users', UserViewSet)
# router.register(r'profiles', UserProfileViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/', include('rest_framework.urls')),
]
"""
    
    with open(project_path / project_name / "urls_template.py", "w") as f:
        f.write(urls_template)
    
    print(f"Django project '{project_name}' created successfully!")
    print(f"Next steps:")
    print(f"1. cd {project_name}")
    print(f"2. pip install -r requirements.txt")
    print(f"3. python manage.py migrate")
    print(f"4. python manage.py createsuperuser")
    print(f"5. python manage.py runserver")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python create_django_project.py <project_name>")
        sys.exit(1)
    
    project_name = sys.argv[1]
    create_django_project(project_name)
