from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Account, Transaction


class AccountFlowTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='ana', password='segura123')
        self.client.force_login(self.user)

    def test_home_page_lists_accounts(self):
        Account.objects.create(user=self.user, name='Cuenta de ahorro', owner='Ana', account_number='001', balance=Decimal('1500.00'))

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Cuenta de ahorro')

    def test_create_transaction_updates_balance(self):
        account = Account.objects.create(user=self.user, name='Cuenta corriente', owner='Luis', account_number='002', balance=Decimal('100.00'))

        response = self.client.post(
            reverse('account_detail', args=[account.pk]),
            {
                'description': 'Pago de sueldo',
                'amount': '250.50',
                'transaction_type': 'deposit',
            },
        )

        self.assertEqual(response.status_code, 302)
        account.refresh_from_db()
        self.assertEqual(account.balance, Decimal('350.50'))
        self.assertTrue(Transaction.objects.filter(description='Pago de sueldo').exists())

    def test_home_page_requires_login(self):
        self.client.logout()
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_users_only_see_their_accounts(self):
        other_user = get_user_model().objects.create_user(username='luis', password='segura123')
        Account.objects.create(user=self.user, name='Cuenta personal', owner='Ana', account_number='010', balance=Decimal('100.00'))
        Account.objects.create(user=other_user, name='Cuenta de Luis', owner='Luis', account_number='011', balance=Decimal('300.00'))

        response = self.client.get(reverse('home'))

        self.assertContains(response, 'Cuenta personal')
        self.assertNotContains(response, 'Cuenta de Luis')
