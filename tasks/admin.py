from django.contrib import admin
from .models import Company, Job, Internship, Profile, Application


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "location")
    search_fields = ("name",)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("id", "role_title", "company", "location", "is_active")
    list_filter = ("is_active", "location")
    search_fields = ("role_title", "company__name")


@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    list_display = ("id", "role_title", "company", "location", "is_active")
    list_filter = ("is_active", "location")
    search_fields = ("role_title", "company__name")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "phone", "location")


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "role_title", "company", "user", "status")
    list_filter = ("status",)
    search_fields = ("role_title", "company__name")