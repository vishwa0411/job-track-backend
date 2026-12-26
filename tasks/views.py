from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate

from rest_framework import status
from rest_framework.decorators import (
    api_view,
    permission_classes,
    parser_classes,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

from .models import Company, Job, Internship, Application, Profile

from .serializers import (
    CompanySerializer,
    JobSerializer,
    InternshipSerializer,
    ApplicationSerializer,
    SignupSerializer,
    ProfileSerializer,
)

from .service import get_filtered_applications, get_application_summary


# COMPANY API
@api_view(["GET", "POST"])
def company_list_create(request):

    if request.method == "GET":
        companies = Company.objects.all().order_by("name")
        serializer = CompanySerializer(companies, many=True)
        return Response(serializer.data)

    serializer = CompanySerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# JOB LIST API
@api_view(["GET"])
def job_list(request):

    jobs = Job.objects.filter(is_active=True).select_related("company")
    serializer = JobSerializer(jobs, many=True)

    return Response(serializer.data)


# JOB DETAILS API
@api_view(["GET"])
def job_detail(request, pk):

    job = get_object_or_404(
        Job.objects.select_related("company"),
        pk=pk,
        is_active=True
    )

    serializer = JobSerializer(job)

    return Response(serializer.data)


# INTERNSHIP LIST API
@api_view(["GET"])
def internship_list(request):

    internships = Internship.objects.filter(
        is_active=True
    ).select_related("company")

    serializer = InternshipSerializer(internships, many=True)

    return Response(serializer.data)


# INTERNSHIP DETAILS API
@api_view(["GET"])
def internship_detail(request, pk):

    internship = get_object_or_404(
        Internship.objects.select_related("company"),
        pk=pk,
        is_active=True
    )

    serializer = InternshipSerializer(internship)

    return Response(serializer.data)


# APPLICATION LIST AND CREATE API
@api_view(["GET", "POST"])
def application_list_create(request):

    if request.method == "GET":

        status_param = request.query_params.get("status")
        search_param = request.query_params.get("search")

        apps = get_filtered_applications(
            status=status_param,
            search=search_param
        )

        serializer = ApplicationSerializer(apps, many=True)

        return Response(serializer.data)

    serializer = ApplicationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# APPLICATION DETAILS API
@api_view(["GET", "PATCH", "DELETE"])
def application_detail(request, pk):

    app = get_object_or_404(Application, pk=pk)

    if request.method == "GET":
        return Response(ApplicationSerializer(app).data)

    if request.method == "PATCH":

        serializer = ApplicationSerializer(
            app,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    app.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)


# APPLICATION SUMMARY API
@api_view(["GET"])
def application_summary(request):

    return Response(get_application_summary())


# SIGNUP API
@api_view(["POST"])
def signup(request):

    serializer = SignupSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            "message": "Account created successfully!",
            "token": token.key,
            "user": {
                "id": user.id,
                "name": user.first_name,
                "email": user.email,
            }
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# LOGIN API
@api_view(["POST"])
def login(request):

    email = request.data.get("email")
    password = request.data.get("password")

    if not email or not password:
        return Response(
            {"error": "Email and password are required."},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(
        username=email,
        password=password
    )

    if user is None:
        return Response(
            {"error": "Invalid email or password."},
            status=status.HTTP_401_UNAUTHORIZED
        )

    token, created = Token.objects.get_or_create(user=user)

    return Response({
        "message": "Login successful!",
        "token": token.key,
        "user": {
            "id": user.id,
            "name": user.first_name,
            "email": user.email
        }
    }, status=status.HTTP_200_OK)


# PROFILE API
@api_view(["GET", "POST", "PUT", "PATCH"])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def profile_api(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "GET":

        serializer = ProfileSerializer(
            profile,
            context={"request": request}
        )

        return Response(serializer.data)

    serializer = ProfileSerializer(
        profile,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            "message": "Profile saved successfully!",
            "profile": serializer.data
        })

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )