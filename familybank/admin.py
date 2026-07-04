from django.contrib import admin

from .models import Account, Transaction


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'account_number', 'balance', 'created_at')
    search_fields = ('name', 'owner', 'account_number')


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('account', 'description', 'transaction_type', 'amount', 'created_at')
    list_filter = ('transaction_type',)
