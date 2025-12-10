from django.db import models

# Create your models here.
# patients/models.py

class Patient(models.Model):
    name = models.CharField(max_length=200)
    date_of_birth = models.DateField()
    contact_number = models.CharField(max_length=15)
    guardian_name = models.CharField(max_length=200, blank=True, null=True)
    guardian_contact_number = models.CharField(max_length=15, blank=True, null=True)
    problem = models.TextField()
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']