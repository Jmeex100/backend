# /home/surecode/Documents/Django/GitHub/ProjectDC/backend/users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from datetime import date


class User(AbstractUser):
    USER_TYPE_CHOICES = [
        ('student', 'Student'),
        ('mentor', 'Mentor'),
    ]

    GENDER_TYPE_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('prefer_not_to_say', 'Prefer not to say'),
    ]

    def user_directory_path(instance, filename):
        return f'profile_images/{instance.username}/{filename}'

    # Custom Fields
    user_type = models.CharField(
        max_length=10,
        choices=USER_TYPE_CHOICES,
        default='student'
    )
    gender = models.CharField(
        max_length=20,
        choices=GENDER_TYPE_CHOICES,
        blank=True,
        null=True
    )
    date_of_birth = models.DateField(
        blank=True,
        null=True
    )
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )
    email = models.EmailField(
        unique=True
    )
    image = models.ImageField(
        upload_to=user_directory_path,
        default='auths/images/empty.png',
        blank=True,
        null=True
    )
    bio = models.TextField(
        blank=True,
        null=True
    )
    department = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    enrollment_year = models.IntegerField(
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Use email as the login field
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']  # username is still required internally

    class Meta:
        ordering = ['-date_joined']

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_user_type_display()})"

    def clean(self):
        if self.date_of_birth and self.date_of_birth > date.today():
            raise ValidationError("Date of birth cannot be in the future.")
        if self.enrollment_year and self.enrollment_year > date.today().year:
            raise ValidationError("Enrollment year cannot be in the future.")

    @property
    def age(self):
        if not self.date_of_birth:
            return None
        today = date.today()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )
