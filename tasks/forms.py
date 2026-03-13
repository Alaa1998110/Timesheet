from django import forms
from .models import Tasks

class TasksForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['task', 'day']
        widgets = {
            'task': forms.Textarea(attrs={'rows': 4, 'cols': 40, 'class': 'form-control'}),
            'day': forms.Select(attrs={'class': 'form-control'}),
        }