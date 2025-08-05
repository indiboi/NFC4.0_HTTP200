from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from google.oauth2 import id_token
from google.auth.transport import requests
from django.contrib.auth.models import User
from django.contrib.auth import login
from medapp.settings import SOCIAL_AUTH_GOOGLE_OAUTH2_KEY, SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET

# Create your views here.

class GoogleLoginAPIView(APIView):
    def post(self, request):
        token = request.data.get("access_token")

        try:
            idinfo = id_token.verify_oauth2_token(token, requests.Request(), SOCIAL_AUTH_GOOGLE_OAUTH2_KEY)
            email = idinfo['email']
            first_name = idinfo.get('given_name', '')
            last_name = idinfo.get('family_name', '')

            user, created = User.objects.get_or_create(email=email, defaults={
                'username': email,
                'first_name': first_name,
                'last_name': last_name
            })

            login(request, user)

            return Response({
                "message" : "Login successful",
                "email" : user.email,
                "username" : user.username,
                "new_user" : created,
            })
        
        except ValueError:
            return Response({"error" : "Invalid token"}, status=status.HTTP_400_BAD_REQUEST)