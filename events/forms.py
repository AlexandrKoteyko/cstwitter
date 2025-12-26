from django import forms
from .models import Event, Comment

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title','event_type','description', 'date', 'end_date', 'location','image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'event_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe the event...'
            }),
            'date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
            'end_date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter event location'
            }),
        }
        labels = {
            'title': 'Назва події',
            'event_type': 'Тип події',
            'description': 'Опис події',
            'date': 'Дата початку',
            'end_date': 'Дата завершення',
            'location': 'Місце проведення',
            'image': 'Зображення події',
        }