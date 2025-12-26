from django import forms
from .models import Material, MediaItem

class MediaItemForm(forms.ModelForm):
    class Meta:
        model = MediaItem
        fields = ['title','file','media_type','description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'file': forms.FileInput(attrs={'class': 'form-control-file'}),
            'media_type': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter description'}),
        }
        labels = {
            'title': 'Назва',
            'file': 'Файл',
            'media_type': 'Тип медіа',
            'description': 'Опис',
        }