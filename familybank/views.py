from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import CreateView, DeleteView, UpdateView

from .forms import AccountForm, TransactionForm
from .models import Account


@login_required
def home(request):
    accounts = Account.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'familybank/home.html', {'accounts': accounts})


@login_required
def account_detail(request, pk):
    account = get_object_or_404(Account, pk=pk, user=request.user)
    transactions = account.transactions.all().order_by('-created_at')

    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.account = account
            amount = Decimal(str(form.cleaned_data['amount']))
            if form.cleaned_data['transaction_type'] == 'deposit':
                account.balance += amount
            else:
                account.balance -= amount
            account.save()
            transaction.save()
            messages.success(request, 'Movimiento registrado correctamente.')
            return redirect('account_detail', pk=account.pk)
    else:
        form = TransactionForm()

    return render(request, 'familybank/account_detail.html', {
        'account': account,
        'transactions': transactions,
        'form': form,
    })


class AccountCreateView(LoginRequiredMixin, CreateView):
    model = Account
    form_class = AccountForm
    template_name = 'familybank/account_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, 'Cuenta creada correctamente.')
        return super().form_valid(form)


class AccountUpdateView(LoginRequiredMixin, UpdateView):
    model = Account
    form_class = AccountForm
    template_name = 'familybank/account_form.html'

    def get_queryset(self):
        return Account.objects.filter(user=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Cuenta actualizada correctamente.')
        return super().form_valid(form)


class AccountDeleteView(LoginRequiredMixin, DeleteView):
    model = Account
    template_name = 'familybank/account_confirm_delete.html'
    success_url = '/'

    def get_queryset(self):
        return Account.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Cuenta eliminada correctamente.')
        return super().delete(request, *args, **kwargs)


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Cuenta creada correctamente. Bienvenido.')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


def signout(request):
    logout(request)
    messages.success(request, 'Sesión cerrada correctamente.')
    return redirect('login')
