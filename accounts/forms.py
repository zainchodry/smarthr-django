from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from . models import User



class RegisterForm(UserCreationForm):
    username = forms.CharField(label='Full-Name', widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.EmailField(label = 'Email', widget = forms.EmailInput(attrs={'class':'form-control'}))
    role = forms.ChoiceField(label = 'Role', choices=User.Role_Choices, widget=forms.Select(attrs = {'class':'form-control'}))
    phone = forms.CharField(label = 'Phone', widget=forms.TextInput(attrs={'class':'form-control'}))
    department = forms.CharField(label = 'Department', widget=forms.TextInput(attrs={'class':'form-control'}))
    designation = forms.CharField(label = 'Designation', widget = forms.TextInput(attrs={'class':'form-control'}))
    password1 = forms.CharField(label = 'Password', widget = forms.PasswordInput(attrs={'class':'form-control'}))
    password2 = forms.CharField(label = 'Confirm-Password', widget = forms.PasswordInput(attrs = {'class':'form-control'}))

    class Meta:
        model = User
        fields = ["username", "email", "role", "phone", "department", "designation", "password1", "password2"]



class LoginForm(AuthenticationForm):
    username = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    def clean(self):
        email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        try:
            user = User.objects.get(email=email)
            # Map email to username for AuthenticationForm
            self.cleaned_data['username'] = user.username
        except User.DoesNotExist:
            raise forms.ValidationError("Invalid email or password")

        return super().clean()

