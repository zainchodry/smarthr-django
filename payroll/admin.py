from django.contrib import admin
from .models import SalaryStructure, PayrollRecord



@admin.register(SalaryStructure)
class SalaryAdmin(admin.ModelAdmin):
    list_display = ("user", "base_salary", "hra", "da", "bonus", "deductions", "total_salary")



@admin.register(PayrollRecord)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ("user", "month", "year", "net_salary", "generated_on")
