from django.contrib import admin
from django.urls import path

from django.contrib.auth import views as auth_views

from familybank.views import (
    AccountCreateView,
    AccountDeleteView,
    AccountUpdateView,
    account_detail,
    home,
    signout,
    signup,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('accounts/new/', AccountCreateView.as_view(), name='account_create'),
    path('accounts/<int:pk>/', account_detail, name='account_detail'),
    path('accounts/<int:pk>/edit/', AccountUpdateView.as_view(), name='account_edit'),
    path('accounts/<int:pk>/delete/', AccountDeleteView.as_view(), name='account_delete'),
    path('signup/', signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', signout, name='logout'),
]
