from django.db import models
from django.contrib.auth.models import AbstractUser



class User(AbstractUser):
    Role_Choices = [
        ("admin", "Admin"),
        ("employee", "Employee"),
        ("hr", "Hr-Manager")
    ]
    role = models.CharField(max_length=20, choices=Role_Choices, default="employee")
    phone = models.CharField(max_length=15, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    designation = models.CharField(max_length=100, blank=True, null=True)
    date_of_joining = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
    


