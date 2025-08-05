from django.urls import path
from .views import CreateFamilyView, JoinFamilyView

urlpatterns = [
    path('create/', CreateFamilyView.as_view(), name='create-family'),
    path('join/', JoinFamilyView.as_view(), name='join-family'),
]