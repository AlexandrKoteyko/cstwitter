from django import forms
from .models import Topic, Message

class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['category', 'title', 'content']
        widgets = {
            'category': forms.Select(attrs={
                'class': 'form-control'}),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введіть назву теми'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Опишіть тему...'
            }),
        }
        labels = {
            'category': 'Категорія',
            'title': 'Назва теми',
            'content': 'Зміст'
        }

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Напишіть повідомлення...'
            }),
        }
        labels = {
            'content': 'Повідомлення'
        }
