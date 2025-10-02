from django.db import models
from django.conf import settings
from django.utils import timezone

class Attendance(models.Model):
    STATUS_CHOICES = (
        ("present", "Present"),
        ("absent", "Absent"),
        ("late", "Late"),
        ("half-day", "Half Day"),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="present")
    remarks = models.TextField(blank=True, null=True)

    def total_hours(self):
        if self.check_in and self.check_out:
            delta = (timezone.datetime.combine(self.date, self.check_out) -
                     timezone.datetime.combine(self.date, self.check_in))
            return round(delta.total_seconds() / 3600, 2)
        return 0

    def __str__(self):
        return f"{self.user.username} - {self.date} ({self.status})"
