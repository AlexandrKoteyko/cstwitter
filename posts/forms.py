from django import forms
from .models import Post, Comment, Hashtag

class PostForm(forms.ModelForm):
    hashtags = forms.CharField(
        required=False,
        help_text='Введіть хештеги через кому: #example1, #example2',
        widget=forms.TextInput(attrs={'placeholder': '#mirage, #mirage2'}), 
    )
    class Meta:
        model = Post
        fields = ['content', 'media_type', 'media_file', 'hashtags']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'max_length': 280,
                'placeholder': 'Що у вас на думці?'
            }),
            'media_type': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'content': 'Текст',
            'media_type': 'Тип медіа',
            'media_file': 'Медіафайл'
        }
    def clean_content(self):
        content = self.cleaned_data.get('content', '')
        if len(content) > 280:
            raise forms.ValidationError('Текст поста не може перевищувати 280 символів.')
        return content

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'max_length': 500,
                'placeholder': 'Напишіть коментар...'
            }),
        }
        labels = {
            'content': 'Коментар'
        }

class HashtagForm(forms.ModelForm):
    class Meta:
        model = Hashtag
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '#example'
            }),
        }

