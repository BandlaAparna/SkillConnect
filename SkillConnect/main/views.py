from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Job
from .serializers import JobSerializer


# ---------------------- BASIC VIEW ----------------------

def home(request):
    return JsonResponse({"message": "Welcome to SkillConnect API"})


# ---------------------- API ENDPOINT: RECRUITER POST JOB ----------------------

@api_view(['POST'])
def post_job(request):
    """
    Recruiters can post a job with title, pay_per_hour, tech_stack, and experience_level.
    Example JSON:
    {
        "title": "Frontend Developer",
        "pay_per_hour": 30,
        "tech_stack": "React, HTML, CSS, JS",
        "experience_level": "Intermediate"
    }
    """
    serializer = JobSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Job posted successfully!", "data": serializer.data},
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
