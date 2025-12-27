from django.db import models

# Create your models here.
from django.db import models
from users.models import User
from projects.models import Project

class Feedback(models.Model):
    STATUS_CHOICES = [
        ('pending','Pending'),
        ('reviewed','Reviewed'),
        ('resolved','Resolved')
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='feedbacks')
    given_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='given_feedbacks')
    given_to = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_feedbacks')
    title = models.CharField(max_length=200)
    comment = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
