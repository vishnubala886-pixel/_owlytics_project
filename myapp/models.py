from django.db import models
from django.utils import timezone

class Freelancer(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20, default="") # <--- NEW CONTACT FIELD
    portfolio = models.URLField(blank=True, null=True)
    role = models.CharField(max_length=100)
    experience = models.CharField(max_length=100, null=True, blank=True)
    available_timing = models.CharField(max_length=100, default="Full-Time") # <--- NEW TIMING FIELD
    skills = models.TextField()  
    created_at = models.DateTimeField(default=timezone.now)
    profile_pic = models.ImageField(upload_to='profiles/', null=True, blank=True)
    banner_pic = models.ImageField(upload_to='banners/', null=True, blank=True)

    def __str__(self):
        return self.name

class ChatMessage(models.Model):
    user_message = models.TextField()
    admin_reply = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    is_read = models.BooleanField(default=False)