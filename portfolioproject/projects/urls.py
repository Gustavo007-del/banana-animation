from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, ProjectImageViewSet, ProjectTagViewSet

router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'project-images', ProjectImageViewSet)
router.register(r'project-tags', ProjectTagViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
