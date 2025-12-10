from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    """
    A custom user model that extends Django's built-in AbstractUser
    to include a role field.
    """
    # Define choices for the user's role
    ROLE_CHOICES = (
        ('doctor', 'Doctor'),
        ('staff', 'Staff'),
        ('admin', 'Admin'),
    )
    
    # Add the role field with choices
    role = models.CharField(
        max_length=20, 
        choices=ROLE_CHOICES, 
        default='staff',  # Default role for new users
        help_text="Designates the user's role in the hospital."
    )

    def __str__(self):
        return self.username