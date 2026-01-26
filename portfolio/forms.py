from django import forms
from .models import PortfolioItem

class PortfolioItemForm(forms.ModelForm):
    class Meta:
        model = PortfolioItem
        fields = ('title', 'description', 'item_type', 'file', 'role', 'game_map', 'weapon')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'item_type': forms.Select(attrs={'class': 'form-control'}),
            'file': forms.FileInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-control'}),
            'game_map': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Наприклад: Mirage, Dust2'
            }),
            'weapon': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Наприклад: AWP, AK-47'
            }),
        }
        labels = {
            'title': 'Назва',
            'description': 'Опис',
            'item_type': 'Тип вмісту',
            'file': 'Файл',
            'role': 'Роль у грі',
            'game_map': 'Карта',
            'weapon': 'Зброя',
        }