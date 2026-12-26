from rest_framework import serializers
from .models import Company, Job, Internship, Application
from django.contrib.auth.models import User
from .models import Company, Job, Internship, Application, Profile


# COMPANY SERIALIZER
class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ["id", "name", "location", "website"]


# JOB SERIALIZER
class JobSerializer(serializers.ModelSerializer):
    company = serializers.CharField(source="company.name", read_only=True)
    role = serializers.CharField(source="role_title", read_only=True)
    type = serializers.CharField(source="employment_type", read_only=True)
    logo = serializers.CharField(source="logo_initial", read_only=True)
    color = serializers.CharField(source="logo_color", read_only=True)

    class Meta:
        model = Job
        fields = [
            "id",
            "company",
            "role",
            "role_title",
            "location",
            "type",
            "experience",
            "salary",
            "positions",
            "skills",
            "description",
            "responsibilities",
            "logo",
            "color",
            "is_active",
        ]


# INTERNSHIP SERIALIZER
class InternshipSerializer(serializers.ModelSerializer):
    company = serializers.CharField(source="company.name", read_only=True)
    role = serializers.CharField(source="role_title", read_only=True)
    logo = serializers.CharField(source="logo_initial", read_only=True)
    color = serializers.CharField(source="logo_color", read_only=True)

    class Meta:
        model = Internship
        fields = [
            "id",
            "company",
            "role",
            "role_title",
            "location",
            "mode",
            "duration",
            "stipend",
            "positions",
            "skills",
            "description",
            "responsibilities",
            "logo",
            "color",
            "is_active",
        ]


# APPLICATION SERIALIZER
class ApplicationSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(
        source="company.name",
        read_only=True
    )

    class Meta:
        model = Application
        fields = [
            "id",
            "company",
            "company_name",
            "role_title",
            "status",
            "applied_date",
            "follow_up_date",
            "notes",
        ]

        read_only_fields = [
            "id",
            "applied_date",
            "company_name"
        ]


# SIGNUP SERIALIZER
class SignupSerializer(serializers.ModelSerializer):

    name = serializers.CharField(write_only=True)

    password = serializers.CharField(
        write_only=True,
        min_length=6
    )

    class Meta:
        model = User
        fields = ["id", "name", "email", "password"]

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def create(self, validated_data):

        name = validated_data.pop("name")

        user = User.objects.create_user(
            username=validated_data["email"],
            first_name=name,
            email=validated_data["email"],
            password=validated_data["password"]
        )

        return user
    # PROFILE SERIALIZER
class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = Profile
        fields = [
            "id",
            "phone",
            "location",
            "education",
            "qualification",
            "experience",
            "skills",
            "about",
            "resume",
        ]

        read_only_fields = ["id"]