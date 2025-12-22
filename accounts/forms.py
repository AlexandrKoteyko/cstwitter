from django import forms

class LoginForm(forms.Form):
    #логин
    username = forms.CharField(label="Логін")

    #палоль
    password = forms.CharField(label="Пароль",widget=forms.PasswordInput)

