from django.db import models

class StudentRecord(models.Model):
    roll_no = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    course = models.CharField(max_length=100)
    semester = models.IntegerField(default=1)
    gpa = models.DecimalField(max_digits=3, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.roll_no} - {self.name}"
