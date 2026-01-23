from rest_framework import serializers
from .models import Project, ProjectImage, ProjectTag, ProjectTechnology
from core.serializers import SkillSerializer

class ProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectImage
        fields = '__all__'

class ProjectTechnologySerializer(serializers.ModelSerializer):
    technology = SkillSerializer(read_only=True)
    
    class Meta:
        model = ProjectTechnology
        fields = '__all__'

class ProjectSerializer(serializers.ModelSerializer):
    images = ProjectImageSerializer(many=True, read_only=True)
    project_techs = ProjectTechnologySerializer(many=True, read_only=True)
    technologies = SkillSerializer(many=True, read_only=True)
    
    class Meta:
        model = Project
        fields = '__all__'

class ProjectTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectTag
        fields = '__all__'
