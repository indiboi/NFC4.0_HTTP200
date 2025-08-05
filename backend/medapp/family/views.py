from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Family, FamilyMember
from .serializers import FamilySerializer, CreateFamilySerializer, JoinFamilySerializer

# Create your views here.

class CreateFamilyView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CreateFamilySerializer(data = request.data)
        if serializer.is_valid():
            family = Family.objects.create(name=serializer.validated_data['name'])
            FamilyMember.objects.create(user=request.user, family=family)
            return Response(FamilySerializer(family).data, status=201)
        return Response(serializer.errors, status=400)
    

class JoinFamilyView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = JoinFamilySerializer(data=request.data)
        if serializer.is_valid():
            try:
                family = Family.objects.get(code=serializer.validated_data['code'])
            except Family.DoesNotExist:
                return Response({"error": "Invalid Family Code"}, status=404)
            
            if FamilyMember.objects.filter(user=request.user).exists():
                return Response({"error": "User already part of the family"}, status=400)
            
            FamilyMember.objects.create(user=request.user, family=family)
            return Response(FamilySerializer(family).data)
        return Response(serializer.errors, status=400)