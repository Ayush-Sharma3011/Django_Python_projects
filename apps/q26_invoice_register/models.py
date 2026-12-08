from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    billing_address = models.TextField()

    def __str__(self):
        return f"{self.name} ({self.company_name})"

class Invoice(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='invoices')
    invoice_number = models.CharField(max_length=50, unique=True)
    issue_date = models.DateField()
    due_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.invoice_number} - {self.customer.company_name} (Rs. {self.total_amount})"

    @property
    def paid_amount(self):
        return sum(p.payment_amount for p in self.payments.all())

    @property
    def balance_due(self):
        return max(0, self.total_amount - self.paid_amount)

class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments')
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=50, default='Bank Transfer')
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Payment Rs. {self.payment_amount} for {self.invoice.invoice_number}"
