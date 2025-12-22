from django import forms

class PostForm(forms.Form):
    #pfujkjdjr
    title = forms.CharField(label="Заголовок",max_length=200)
    #текст
    content = forms.CharField(label="Текст посту",widget=forms.Textarea())