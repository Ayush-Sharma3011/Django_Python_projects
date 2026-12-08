from django.db import models

class SportsEquipment(models.Model):
    name = models.CharField(max_length=100)
    sport = models.CharField(max_length=50)
    quantity_total = models.IntegerField(default=10)
    quantity_available = models.IntegerField(default=10)
    condition = models.CharField(max_length=50, default='Good')

    def __str__(self):
        return f"{self.name} ({self.sport})"

class MaintenanceCheck(models.Model):
    equipment = models.ForeignKey(SportsEquipment, on_delete=models.CASCADE, related_name='maintenance_checks')
    check_date = models.DateField()
    performed_by = models.CharField(max_length=100)
    notes = models.TextField()
    status = models.CharField(max_length=50, default='Operational')
    logged_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Check on {self.equipment.name} ({self.check_date})"
