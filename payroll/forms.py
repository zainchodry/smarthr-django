from django import forms
from .models import SalaryStructure



class SalaryForm(forms.ModelForm):
    class Meta:
        model = SalaryStructure
        fields = ["base_salary", "hra", "da", "bonus", "deductions"]
