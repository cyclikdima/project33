from django import forms
from datetime import date
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
import re
from .models import UserProfile

class RegisterForm(forms.Form):
    username = forms.CharField(max_length=20, 
        error_messages={
            "required": "Введіть логін",
        }
    )
    email = forms.EmailField(
        error_messages={
            "required": "Введіть email",
            "invalid": "Некоректний формат email",
        }
    )
    password = forms.CharField(widget=forms.PasswordInput(render_value=True),
        error_messages={
            "required": "Введіть пароль",
        }
    )
    confirm_password = forms.CharField(widget=forms.PasswordInput(render_value=True))
    birth_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date"}),
        error_messages={
            "invalid": "Некоректна дата",
        }
    )
    phone = forms.CharField(
        error_messages={
            "required": "Введіть номер телефону",
        }
    )

    def clean_username(self):
        username = self.cleaned_data["username"]
        
        if ":" in username:
            raise ValidationError('Логін не повинен містити символ ":"')

        if User.objects.filter(username=username).exists():
            raise ValidationError("Такий логін вже існує")

        return username

    def clean_email(self):
        email = self.cleaned_data["email"]

        if User.objects.filter(email=email).exists():
            raise ValidationError("Такий email вже існує")

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "Паролі не співпадають")

        return cleaned_data

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        
        if not re.fullmatch(r"\+?\d{10,15}", phone):
            raise ValidationError(
                "Телефон повинен містити 10-15 цифр"
            )

        if UserProfile.objects.filter(phone=phone).exists():
            raise ValidationError("Такий номер вже існує")
            
        return phone

    def clean_birth_date(self):
        birth_date = self.cleaned_data.get("birth_date")

        if not birth_date:
            return birth_date

        today = date.today()

        if birth_date >= today:
            raise ValidationError("Дата народження повинна бути у минулому")

        min_birth_date = date(today.year - 18, today.month, today.day)

        if birth_date > min_birth_date:
            raise ValidationError("Мінімальний вік — 18 років")

        return birth_date

