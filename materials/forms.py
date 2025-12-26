from django import forms
from .models import Material, MaterialCategory

class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['title','description','category', 'file','link','youtube_embed']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введіть назву матеріалу'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Опишіть матеріал...'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'file': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
            'link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введіть посилання на матеріал'
            }),
            'youtube_embed': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Введіть YouTube embed код'
            }),
        }
        labels = {
            'title': 'Назва матеріалу',
            'description': 'Опис матеріалу',  
            'category': 'Категорія',
            'file': 'Файл матеріалу',   
            'link': 'Посилання на матеріал',
            'youtube_embed': 'YouTube embed код',                      
        }