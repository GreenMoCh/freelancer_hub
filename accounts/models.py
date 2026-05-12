from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('CLIENT', 'Client'),
        ('FREELANCER', 'Freelancer'),
    )

    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    bio = models.TextField(blank=True)

    profile_picture = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

class FreelancerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)

    skills = models.TextField()

    experience = models.TextField(blank=True)

    hourly_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    github = models.URLField(blank=True)

    linkedin = models.URLField(blank=True)

    portfolio = models.URLField(blank=True)

    def __str__(self):
        return self.user.email


class ClientProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    company_name = models.CharField(
        max_length=255,
        blank=True
    )

    company_description = models.TextField(blank=True)

    website = models.URLField(blank=True)

    def __str__(self):
        return self.user.email