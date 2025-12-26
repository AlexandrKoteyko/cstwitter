from django import forms
from .models import Survey, Question, Choice

class SurveyForm(forms.ModelForm):
    class Meta:
        model = Survey
        fields = ['title', 'description', 'is_active', 'is_multipage']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'description': forms.Textarea(attrs={'class': 'form-control','rows': 3,'placeholder': 'Enter description'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_multipage': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'title': 'Назва',
            'description': 'Опис',
            'is_active': 'Активний',
            'is_multipage': 'Багатосторінковий',
        }

class ChoiseForm(forms.ModelForm):
    class Meta:
        model = Choice
        fields = ['text']
        widgets = {
            'text': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter choice text'}),
        }
        labels = {
            'text': 'Текст варіанту',
        }

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['text','page','order']
        widgets = {
            'text': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter question text'}),
            'page': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter page number'}),
            'order': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter order number'}),
        }
        labels = {
            'text': 'Текст питання',
            'page': 'Сторінка',
            'order': 'Номер',
        }

class SurveyResponseForm(forms.Form):
    def __init__(self, *args, **kwargs):
        questions = kwargs.pop('questions')
        super().__init__(*args, **kwargs)
        for question in questions:
            choices = question.choices.all()
            if choices:
                self.fields[f'question_{question.id}'] = forms.ModelChoiceField(
                    queryset=choices,
                    widget=forms.RadioSelect,
                    label=question.text,    
                    required=True
                )