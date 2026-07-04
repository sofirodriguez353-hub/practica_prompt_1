from decimal import Decimal

from django.conf import settings
from django.db import models
from django.urls import reverse


class Account(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='accounts', on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    owner = models.CharField(max_length=120)
    account_number = models.CharField(max_length=20, unique=True)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.owner})"

    def get_absolute_url(self):
        return reverse('account_detail', args=[self.pk])


class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('deposit', 'Depósito'),
        ('withdrawal', 'Retiro'),
    )

    account = models.ForeignKey(Account, related_name='transactions', on_delete=models.CASCADE)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.description} - {self.get_transaction_type_display()}"
