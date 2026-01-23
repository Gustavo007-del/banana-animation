from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.core.cache import cache
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers
from .models import Profile, Skill, Experience, Education
from .serializers import ProfileSerializer, SkillSerializer, ExperienceSerializer, EducationSerializer

class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    
    def get_serializer_context(self):
        return {'request': self.request}
    
    @method_decorator(cache_page(60 * 15))
    @method_decorator(vary_on_headers('Authorization'))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

class ProfileViewSet(BaseViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        profile = Profile.objects.first()
        if profile:
            serializer = self.get_serializer(profile)
            return Response(serializer.data)
        return Response({"detail": "Profile not found"}, status=status.HTTP_404_NOT_FOUND)

class SkillViewSet(BaseViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    
    def get_queryset(self):
        category = self.request.query_params.get('category', None)
        if category:
            return Skill.objects.filter(category=category)
        return Skill.objects.all()

class ExperienceViewSet(BaseViewSet):
    queryset = Experience.objects.all().order_by('-start_date')
    serializer_class = ExperienceSerializer
    
    @action(detail=False, methods=['get'])
    def current(self, request):
        current_jobs = Experience.objects.filter(current=True).order_by('-start_date')
        serializer = self.get_serializer(current_jobs, many=True)
        return Response(serializer.data)

class EducationViewSet(BaseViewSet):
    queryset = Education.objects.all().order_by('-start_date')
    serializer_class = EducationSerializer
