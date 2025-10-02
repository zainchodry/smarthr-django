from django import forms
from .models import Attendance


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ["check_in", "check_out", "status", "remarks"]

        widgets = {
            "check_in": forms.TimeInput(attrs={"class": "form-control", "type": "time"}),
            "check_out": forms.TimeInput(attrs={"class": "form-control", "type": "time"}),
            "status": forms.Select(attrs={"class": "form-control"}),
            "remarks": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }
