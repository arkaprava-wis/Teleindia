from django import forms
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import forms as auth_forms
from django.forms.widgets import Select, Textarea


class BaseForm(forms.Form):
    required_css_class = 'required'

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('label_suffix', '')  # Set label_suffix

        super().__init__(*args, **kwargs)

        # Add Bootstrap classes to form elements
        for field_name, field in self.fields.items():

            if isinstance(field.widget, Textarea):
                widget_attrs = {'class': 'form-control', 'rows': 3, 'style': 'height: 80px'}

            # if isinstance(field.widget, TimeInput):
            #     widget_attrs = {'type': 'time', 'class': 'form-control'}

            elif field.widget.input_type == 'password':
                widget_attrs = {'class': 'form-control', 'placeholder': '* * * * * * * *'}
            elif field.widget.input_type == 'checkbox':
                widget_attrs = {'class': 'form-check-input', 'placeholder': ' '}
            elif field.widget.input_type == 'select':
                widget_attrs = {'class': 'form-select', 'placeholder': ' '}
            else:
                widget_attrs = {'class': 'form-control', 'placeholder': f'{self.fields[field_name].label}'}

            if 'class' in field.widget.attrs:
                widget_attrs['class'] += ' ' + field.widget.attrs['class']

            field.widget.attrs = widget_attrs

            if isinstance(field.widget, Select):
                field.empty_label = _('Select')


class UserLoginForm(BaseForm, auth_forms.AuthenticationForm):
    username = auth_forms.UsernameField(widget=forms.TextInput(attrs={'autofocus': True}))


class PasswordChangeForm(BaseForm, auth_forms.PasswordChangeForm):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['old_password'].label = 'Old Password'
        self.fields['new_password1'].label = 'New Password'
        self.fields['new_password2'].label = 'Confirm Password'
        
