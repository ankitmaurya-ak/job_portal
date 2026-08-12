from django.db import models
from django.contrib.auth.models import User



class UserProfile(models.Model):

    ROLE_CHOICES = (
        ('candidate','Candidate'),
        ('recruiter','Recruiter'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    location = models.CharField(
        max_length=100,
        blank=True
    )

    skills = models.TextField(
        blank=True
    )

    bio = models.TextField(
        blank=True
    )

    profile_image = models.ImageField(
        upload_to='profiles/',
        default='default.png'
    )

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username