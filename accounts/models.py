from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Application(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='applications')

    STATUS_CHOICES=[
        ('APPLIED', 'Applied'),
        ('INTERVIEW', 'Interview'),
        ('SELECTED', 'Selected'),
        ('REJECTED', 'Rejected'),
    ]

    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    status = models.CharField(max_length=20,
    choices=STATUS_CHOICES
    )
    applied_date=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.company


class Resume(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='resume'
    )

    resume = models.FileField(upload_to='resumes/')

    uploaded_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username


class ApplicationStatusHistory(models.Model):

    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name='status_history'
    )

    old_status = models.CharField(max_length=20)

    new_status = models.CharField(max_length=20)

    changed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.application.company}: {self.old_status} to {self.new_status}"