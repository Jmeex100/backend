from django.db import models

# Create your models here.
from django.db import models
from django.core.exceptions import ValidationError
from users.models import User

class Project(models.Model):
    STATUS_CHOICES = [
        ('idea', 'Idea'),
        ('proposal', 'Proposal Draft'),
        ('approved', 'Approved'),
        ('in_progress', 'In Progress'),
        ('testing', 'Testing'),
        ('completed', 'Completed'),
        ('submitted', 'Submitted'),
    ]

    PROJECT_TYPE_CHOICES = [
        ('web', 'Web Application'),
        ('mobile', 'Mobile Application'),
        ('desktop', 'Desktop Application'),
        ('research', 'Research'),
        ('hardware', 'Hardware'),
        ('hybrid', 'Hybrid'),
    ]

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='student_projects'
    )
    mentor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='mentor_projects'
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    project_type = models.CharField(
        max_length=20,
        choices=PROJECT_TYPE_CHOICES,
        default='web'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='idea'
    )
    technology_stack = models.JSONField(default=list, blank=True)
    start_date = models.DateField()
    expected_end_date = models.DateField()
    actual_end_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['student', 'title']
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def clean(self):
        if self.student.user_type != 'student':
            raise ValidationError("Project owner must be a student.")
        if self.mentor and self.mentor.user_type != 'mentor':
            raise ValidationError("Assigned mentor must be a mentor.")

from django.db import models
from .models import Project

class Proposal(models.Model):
    project = models.OneToOneField(
        Project,
        on_delete=models.CASCADE,
        related_name='proposal'
    )
    introduction = models.TextField(blank=True)
    background = models.TextField(blank=True)
    objectives = models.JSONField(default=list, blank=True)
    problem_statement = models.TextField(blank=True)
    proposed_system = models.TextField(blank=True)
    methodology = models.TextField(blank=True)
    expected_outcomes = models.TextField(blank=True)
    references = models.TextField(blank=True)
    version = models.IntegerField(default=1)
    is_submitted = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Proposal - {self.project.title}"
