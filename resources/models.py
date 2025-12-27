from django.db import models

# Create your models here.
from django.db import models
from users.models import User

class ResourceCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class Resource(models.Model):
    RESOURCE_TYPE_CHOICES = [
        ('template','Template'),
        ('guide','Guide'),
        ('example','Example'),
        ('tool','Tool'),
    ]

    category = models.ForeignKey(ResourceCategory, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPE_CHOICES)
    file = models.FileField(upload_to='resources/', blank=True, null=True)
    external_url = models.URLField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
