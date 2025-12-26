from django import forms
from .models import PortfolioItem

class PortfolioItemForm(forms.ModelForm):
    class Meta:
        model = PortfolioItem
        fields = ['title', 'description','item_type', 'file','role','game_map','weopon']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description'}),
            'item_type': forms.Select(attrs={'class': 'form-control'}),
            'file': forms.FileInput(attrs={'class': 'form-control-file'}),
            'role': forms.Select(attrs={'class': 'form-control', 'placeholder': 'Enter role'}),
            'game_map': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter game map'}),
            'weopon': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter weapon'}),
        }
        labels = {
            'title': 'Назва',
            'description': 'Опис',
            'item_type': 'Тип елемента',
            'file': 'Файл',
            'role': 'Роль',
            'game_map': 'Карта',
            'weopon': 'Зброя',
        }