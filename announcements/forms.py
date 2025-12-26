from django import forms
from .models import Announcement

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['title', 'content', 'announcement_type', 'is_pinned',]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введіть заголовок оголошення'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Опишіть оголошення...'
            }),
            'announcement_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'is_pinned': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        labels = {
            'title': 'Заголовок',
            'content': 'Зміст',
            'announcement_type': 'Тип оголошення',
            'is_pinned': 'Закріпити оголошення'
        }

