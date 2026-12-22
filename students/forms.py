
from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
from .models import Application

class ApplicationStatusForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['status']