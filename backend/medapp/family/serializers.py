from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Family, FamilyMember

class FamilySerializer(serializers.ModelSerializer):
    class Meta: 
        model = Family
        fields = ['id', 'name', 'code']

class JoinFamilySerializer(serializers.ModelSerializer):
    code = serializers.CharField()

class CreateFamilySerializer(serializers.ModelSerializer):
    name = serializers.CharField()