from django import forms
from .models import Task
from django.contrib.auth.forms import AuthenticationForm

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        exclude = ['user']
        widgets = {
        'title': forms.TextInput(attrs={'class': 'form-control'}),
        'desc': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        'due_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        'status': forms.Select(attrs={'class': 'form-select'}),
    }

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'})
    )
