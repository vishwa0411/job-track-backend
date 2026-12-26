from django.urls import path
from . import views


urlpatterns = [

    # Company
    path("companies/", views.company_list_create, name="company-list-create"),

    # Jobs
    path("jobs/", views.job_list, name="job-list"),
    path("jobs/<int:pk>/", views.job_detail, name="job-detail"),

    # Internships
    path("internships/", views.internship_list, name="internship-list"),
    path("internships/<int:pk>/", views.internship_detail, name="internship-detail"),

    # Applications
    path("applications/", views.application_list_create, name="application-list-create"),
    path("applications/<int:pk>/", views.application_detail, name="application-detail"),
    path("applications/summary/", views.application_summary, name="application-summary"),
path("signup/", views.signup, name="signup"),
path("login/", views.login, name="login"),
path("profile/", views.profile_api, name="profile-api"),
]