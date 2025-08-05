from django.db import models
import uuid
from django.contrib.auth.models import User
# Create your models here.

class Family(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True, default=uuid.uuid4().hex[:10].upper())

    def __str__(self):
        return self.name
    
class FamilyMember(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    family = models.ForeignKey(Family, on_delete=models.CASCADE, related_name="members")

    def __str__(self):
        return f"{self.user.username} - {self.family.name}"
