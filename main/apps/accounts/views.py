from django.contrib import messages
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _


from .forms import UserLoginForm, PasswordChangeForm


class LoginView(auth_views.LoginView):
    template_name = 'accounts/login.html'
    form_class = UserLoginForm
    next_page = reverse_lazy('dashboard')
    extra_context = {
        'title': _('Login')
    }


class LogoutView(auth_views.LogoutView):
    next_page = reverse_lazy('index')
    template_name = 'accounts/logout.html'
    extra_context = {
        'title': _('Logout')
    }


class PasswordChangeView(auth_views.PasswordChangeView):
    template_name = 'accounts/change_password.html'
    form_class = PasswordChangeForm
    success_url = reverse_lazy('accounts:change_password')
    extra_context = {
        'title': _('Change Password'),
        'cancel_url': reverse_lazy('dashboard'),
    }

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Your password has been submitted successfully!")
        return response