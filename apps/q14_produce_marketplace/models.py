from django.db import models
from django.contrib.auth.models import User

class ProduceCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Produce(models.Model):
    category = models.ForeignKey(ProduceCategory, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=100)
    farmer_name = models.CharField(max_length=100)
    price_per_unit = models.DecimalField(max_digits=6, decimal_places=2)
    stock_quantity = models.IntegerField(default=50)
    unit = models.CharField(max_length=20, default='kg')

    def __str__(self):
        return f"{self.name} (Rs. {self.price_per_unit}/{self.unit})"

class BuyerEnquiry(models.Model):
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='produce_enquiries')
    produce = models.ForeignKey(Produce, on_delete=models.CASCADE, related_name='enquiries')
    quantity = models.IntegerField(default=5)
    contact_number = models.CharField(max_length=20)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order: {self.buyer.username} for {self.quantity} {self.produce.unit} {self.produce.name}"
