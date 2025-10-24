from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        # Yahan humein 'password' likhne ki zaroorat nahi hai.
        # UserCreationForm apne aap 'Password' aur 'Confirm Password'
        # wale fields add kar deta hai.
        fields = ('username', 'email', 'first_name', 'last_name')


class CustomAuthenticationForm(AuthenticationForm):
    # Yeh form login ke liye hai, isse waise hi rehne do
    username = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'autofocus': True}))