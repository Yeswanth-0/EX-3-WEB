from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "roll_number", "email", "department"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter student name"}),
            "roll_number": forms.TextInput(attrs={"placeholder": "Enter roll number"}),
            "email": forms.EmailInput(attrs={"placeholder": "Enter email address"}),
            "department": forms.TextInput(attrs={"placeholder": "Enter department"}),
        }
