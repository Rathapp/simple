from django import forms
from .models import employee

class employeeForm(forms.ModelForm):
    class Meta:
        model=employee
        fields = '__all__'

        widgets={
            "name": forms.TextInput(attrs={"class": "form-control","placeholder":"Enter name"}),
            "position": forms.TextInput(attrs={"class": "form-control","placeholder":"Enter position"}),
            "office": forms.TextInput(attrs={"class": "form-control","placeholder":"Enter office"}),
            "age": forms.NumberInput(attrs={"class": "form-control","placeholder":"Enter age"}),
            "start_date": forms.DateInput(attrs={"class": "form-control","placeholder":"Enter date","type":"date"}),
            "salary": forms.NumberInput(attrs={"class": "form-control","placeholder":"Enter salary"}),
        }

 