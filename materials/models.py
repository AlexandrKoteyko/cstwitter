from django.db import models

class Material(models.Model):
    CATEEGORY_CHOICES = [
        ('guide', 'Гайд'),
        ('config', 'Конфіг'),
        ('tutorial', 'Навчальний матеріал'),
        ('other', 'Інше'),
    ]
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='materials/', blank=True, null=True)
    link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=20, choices=CATEEGORY_CHOICES, default='other')
    description = models.TextField(blank=True, max_length=1000)
    link = models.URLField(blank=True)
    downloads = models.PositiveIntegerField(default=0)
    youtube_embed = models.TextField(blank=True,help_text="Вставте код для вбудовування YouTube відео тут.")
    

    def __str__(self):
        return self.title
