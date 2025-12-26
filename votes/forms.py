from django import forms
from .models import Vote, VoteOption

class VoteForm(forms.ModelForm):
    class Meta:
        model = Vote
        fields = ['title','description','vote_type','is_active','end_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter vote title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter description'}),
            'vote_type': forms.Select(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'end_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }
        labels = {
            'title': 'Назва',
            'description': 'Опис',
            'vote_type': 'Тип голосування',
            'is_active': 'Активне',
            'end_date': 'Дата завершення',
        }

class VoteOptionForm(forms.ModelForm):
    class Meta:
        model = VoteOption
        fields = ['text', 'image']
        widgets = {
            'text': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter option text'}),
            'image': forms.FileInput(attrs={'class': 'form-control-file'}),
        }
        labels = {
            'text': 'Текст варіанту',
            'image': 'Зображення',
        }

class UserVoteForm(forms.Form):
    option = forms.ModelChoiceField(
        queryset=VoteOption.objects.none(),
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        label='Виберіть варіант голосування'
    )

    def __init__(self, *args, **kwargs):
        vote = kwargs.pop('vote', None)
        super().__init__(*args, **kwargs)
        if vote:
            self.fields['option'].queryset = vote.option.all()
