from rest_framework import serializers
from .models import Profile, Skill, Experience, Education

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = '__all__'

class ExperienceSerializer(serializers.ModelSerializer):
    technologies = SkillSerializer(many=True, read_only=True)
    
    class Meta:
        model = Experience
        fields = '__all__'

class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = '__all__'

class ProfileSerializer(serializers.ModelSerializer):
    skills = SkillSerializer(source='user.skill_set', many=True, read_only=True)
    experiences = ExperienceSerializer(source='user.experience_set', many=True, read_only=True)
    education = EducationSerializer(source='user.education_set', many=True, read_only=True)
    
    class Meta:
        model = Profile
        fields = '__all__'
