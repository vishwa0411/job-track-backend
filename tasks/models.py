from django.db import models
from django.conf import settings


# COMPANY MODEL
class Company(models.Model):
    name = models.CharField(max_length=150, unique=True)
    location = models.CharField(max_length=120, blank=True)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.name


# JOB MODEL
class Job(models.Model):
    company = models.ForeignKey(
        Company, on_delete=models.CASCADE, related_name="jobs"
    )
    role_title = models.CharField(max_length=150)
    location = models.CharField(max_length=120)
    employment_type = models.CharField(max_length=50)
    experience = models.CharField(max_length=50)
    salary = models.CharField(max_length=100)
    positions = models.IntegerField(default=1)
    skills = models.JSONField(default=list)
    description = models.TextField()
    responsibilities = models.JSONField(default=list)
    logo_initial = models.CharField(max_length=5, blank=True)
    logo_color = models.CharField(max_length=30, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.role_title


# INTERNSHIP MODEL
class Internship(models.Model):
    company = models.ForeignKey(
        Company, on_delete=models.CASCADE, related_name="internships"
    )
    role_title = models.CharField(max_length=150)
    location = models.CharField(max_length=120)
    mode = models.CharField(max_length=50)
    duration = models.CharField(max_length=50)
    stipend = models.CharField(max_length=100)
    positions = models.IntegerField(default=1)
    skills = models.JSONField(default=list)
    description = models.TextField()
    responsibilities = models.JSONField(default=list)
    logo_initial = models.CharField(max_length=5, blank=True)
    logo_color = models.CharField(max_length=30, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.role_title


# USER PROFILE MODEL
class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=150, blank=True)
    education = models.CharField(max_length=150, blank=True)
    qualification = models.CharField(max_length=150, blank=True)
    experience = models.CharField(max_length=100, blank=True)
    skills = models.TextField(blank=True)
    about = models.TextField(blank=True)
    resume = models.FileField(
        upload_to="resumes/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username


# APPLICATION MODEL
class Application(models.Model):

    STATUS_CHOICES = [
        ("APPLIED", "Applied"),
        ("INTERVIEW", "Interview"),
        ("OFFER", "Selected"),
        ("REJECTED", "Rejected"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="applications"
    )

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="applications"
    )

    internship = models.ForeignKey(
        Internship,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="applications"
    )

    role_title = models.CharField(max_length=150)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="APPLIED"
    )

    applied_date = models.DateField(auto_now_add=True)
    follow_up_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.role_title} - {self.company.name}"