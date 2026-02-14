from django.db import models

# Create your models here.
from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject


from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100, unique=True,null=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='services/',null=True)  # Upload images to 'media/services/' directory
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

from django.db import models

class Workers(models.Model):
    ROLES = [
        ('Admin', 'Admin'),
        ('Guard', 'Guard'),
        ('Technician', 'Technician'),
        ('Manager', 'Manager'),
        ('HR', 'HR'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    role = models.CharField(max_length=50, choices=ROLES)
    date_joined = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.role}"

from django.db import models
from django.contrib.auth.models import User

class ServiceRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # User making the request
    service = models.ForeignKey(Service, on_delete=models.CASCADE)  # Requested service
    details = models.TextField(blank=True, null=True)  # Additional details from the user
    date = models.DateField(blank=True, null=True)  # Date of the requested service
    time = models.TimeField(blank=True, null=True)  # Time of the requested service
    duration = models.PositiveIntegerField(blank=True, null=True)  # Duration in hours
    request_date = models.DateTimeField(auto_now_add=True)  # Automatically set when created
    status = models.CharField(
        max_length=50,
        choices=[
            ('Pending', 'Pending'),
            ('Approved', 'Approved'),
            ('Rejected', 'Rejected'),
        ],
        default='Pending',
    )

    def __str__(self):
        return f"Request by {self.user.username} for {self.service.name}"

from django.db import models
from django.contrib.auth.models import User

class ApprovedRequests(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    service = models.ForeignKey(Service, on_delete=models.CASCADE, null=True)
    details = models.TextField( null=True)
    request_date = models.DateField( null=True)
    approved_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.service.name}"
