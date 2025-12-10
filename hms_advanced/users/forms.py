from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    """
    A form for creating new users, including the custom role field.
    """
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('role',)

class CustomUserChangeForm(UserChangeForm):
    """
    A form for updating existing users, including the custom role field.
    """
    class Meta:
        model = CustomUser
        fields = UserChangeForm.Meta.fields
