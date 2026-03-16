from django import forms
from students.models import Students

class studentsForm(forms.ModelForm):
    class Meta:
        model = Students
        fields = ['name', 'contact', 'email', 'age']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.TextInput(attrs={'class': 'form-control'}),
        }