from django.db import models

class Event(models.Model):
    EVENT_TYPES = [
        ('patch', 'Оновлення та патчі'),
        ('tournament', 'Турнір'),
        ('competition', 'Змагання'),
        ('other', 'Інше')
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    end_date = models.DateTimeField(blank=True, null=True)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES, default='other')
    location = models.CharField(max_length=200, blank=True) 
    image = models.ImageField(upload_to='events/images/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title