from django.db import models
from django.conf import settings
from django.core.validators import MaxLengthValidator

class Post(models.Model):
    MEDIA_CHOICES = [
        ('image', 'Зображення'),
        ('video', 'Відео'),
        ('audio', 'Аудіо'),
        ('document', 'Документ'),
        ('none', 'Без медіа'),
    ]
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField(validators=[MaxLengthValidator(280)], verbose_name='Текст поста')
    created_at = models.DateTimeField(auto_now_add=True)
    media_type = models.CharField(max_length=10, choices=MEDIA_CHOICES, default='none')
    media_file = models.FileField(upload_to='posts/media/', blank=True, null=True)
    is_pinned = models.BooleanField(default=False)
    likes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='liked_posts', blank=True)
    hashtags = models.ManyToManyField('Hashtag', related_name='posts', blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.author.username}: {self.content[:50]}"
class Hashtag(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField(validators=[MaxLengthValidator(280)], verbose_name='Текст коментаря')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.author.username} on {self.post.id}: {self.content[:50]}"

