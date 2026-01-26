from django import forms
from .models import Material

class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ('title', 'description', 'category', 'file', 'link', 'youtube_embed')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'file': forms.FileInput(attrs={'class': 'form-control'}),
            'link': forms.URLInput(attrs={'class': 'form-control'}),
            'youtube_embed': forms.Textarea(attrs={
                'rows': 3,
                'class': 'form-control',
                'placeholder': 'Вставте HTML код для вбудовування'
            }),
        }
        labels = {
            'title': 'Назва',
            'description': 'Опис',
            'category': 'Категорія',
            'file': 'Файл',
            'link': 'Посилання',
            'youtube_embed': 'YouTube вбудовування',
        }