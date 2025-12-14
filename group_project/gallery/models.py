from django.db import models
from django.contrib.auth.models import User

class Media(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='gallery/')
    approved = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)
