
from django import forms
from .models import Application
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class ApplicationForm(forms.ModelForm):

    class Meta:
        model = Application
        fields = ['company', 'role', 'status']

        widgets = {
            'company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name'
            }),
            'role': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter job role'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if self.user is not None:
            self.instance.user = self.user

    def clean_company(self):
        company = self.cleaned_data['company']

        if len(company) < 3:
            raise forms.ValidationError(
                "Company name must be at least 3 characters long."
            )

        return company

    def clean_role(self):
        role = self.cleaned_data['role']

        if not role.strip():
            raise forms.ValidationError(
                "Role cannot be empty or only spaces."
            )

        return role

    def clean(self):
        cleaned_data = super().clean()

        company = cleaned_data.get('company')
        role = cleaned_data.get('role')

        if company and role:
            exists = Application.objects.filter(
                user=self.user,
                company=company,
                role=role
            ).exclude(pk=self.instance.pk).exists()

            if exists:
                raise forms.ValidationError(
                    "You already have this application."
                )

        return cleaned_data


class SignupForm(UserCreationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': f'Enter {field.label.lower()}'
            })


class LoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your username'
        })

        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your password'
        })
