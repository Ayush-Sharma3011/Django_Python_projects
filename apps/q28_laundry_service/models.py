from django.db import models
from django.contrib.auth.models import User

class LaundryService(models.Model):
    service_name = models.CharField(max_length=100)
    price_per_kg = models.DecimalField(max_digits=6, decimal_places=2)
    turnaround_hours = models.IntegerField(default=24)
    description = models.TextField()

    def __str__(self):
        return f"{self.service_name} (Rs. {self.price_per_kg}/kg)"

class LaundryOrder(models.Model):
    STATUS_CHOICES = [('Placed', 'Placed'), ('In Wash', 'In Wash'), ('Ready', 'Ready for Delivery'), ('Delivered', 'Delivered')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='laundry_orders')
    service = models.ForeignKey(LaundryService, on_delete=models.CASCADE, related_name='orders')
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2, default=3.0)
    pickup_address = models.CharField(max_length=200)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Placed')

    def __str__(self):
        return f"Order #{self.id} by {self.user.username} ({self.status})"

    @property
    def total_cost(self):
        return self.weight_kg * self.service.price_per_kg
