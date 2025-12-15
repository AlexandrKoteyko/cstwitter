from django.db import models
from django.conf import settings

class Media(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    file = models.FileField(upload_to='media/')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
