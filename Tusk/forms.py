from django.forms import ModelForm
from django import forms
from .models import Tusks

class TuskForm(forms.ModelForm):
    class Meta :
        model = Tusks
        fields = ['title', 'target',  'importance']

        widgets = {
            'title': forms.TelInput(attrs={
                'class':'form-control',
                'placeholder':'Введите название задачи...',

            }),
            'target': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Опишите, что нужно сделать...'
            })

        }