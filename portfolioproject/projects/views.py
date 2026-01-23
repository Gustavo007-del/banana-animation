from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers
from .models import Project, ProjectImage, ProjectTag, ProjectTechnology
from .serializers import ProjectSerializer, ProjectImageSerializer, ProjectTagSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    
    def get_queryset(self):
        queryset = Project.objects.all()
        status_filter = self.request.query_params.get('status', 'published')
        featured = self.request.query_params.get('featured', None)
        
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        if featured == 'true':
            queryset = queryset.filter(featured=True)
            
        return queryset.order_by('-created_at')
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        featured_projects = Project.objects.filter(featured=True, status='published').order_by('-created_at')
        serializer = self.get_serializer(featured_projects, many=True)
        return Response(serializer.data)
    
    @method_decorator(cache_page(60 * 30))
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

class ProjectImageViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = ProjectImage.objects.all()
    serializer_class = ProjectImageSerializer
    
    def get_queryset(self):
        project_id = self.request.query_params.get('project', None)
        if project_id:
            return ProjectImage.objects.filter(project_id=project_id).order_by('order')
        return ProjectImage.objects.all().order_by('order')

class ProjectTagViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = ProjectTag.objects.all()
    serializer_class = ProjectTagSerializer
