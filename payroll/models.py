from django.db import models
from django.conf import settings
from django.utils import timezone

class SalaryStructure(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    base_salary = models.DecimalField(max_digits=10, decimal_places=2)
    hra = models.DecimalField(max_digits=10, decimal_places=2, default=0)  # House Rent Allowance
    da = models.DecimalField(max_digits=10, decimal_places=2, default=0)   # Dearness Allowance
    bonus = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def total_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus - self.deductions

    def __str__(self):
        return f"{self.user.username} - {self.base_salary}"

class PayrollRecord(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    year = models.IntegerField(default=timezone.now().year)
    generated_on = models.DateTimeField(default=timezone.now)
    net_salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.user.username} - {self.month}/{self.year}"
    

