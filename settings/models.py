from django.db import models

# Create your models here.
from django.db import models
from users.models import User

class UserSettings(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='settings')
    theme = models.CharField(
        max_length=10,
        choices=[('light','Light'),('dark','Dark')],
        default='light'
    )
    notifications_enabled = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username
