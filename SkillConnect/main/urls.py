from django.urls import path
from . import views

urlpatterns = [
    # Home page (optional)
    path('', views.home, name='home'),

    # === Recruiter Job Posting API ===
    path('api/recruiter/post-job/', views.post_job, name='post_job'),

    # === Freelancer Job Listing & Application API ===
    path('api/freelancer/jobs/', views.view_jobs, name='view_jobs'),
    path('api/freelancer/apply/<int:job_id>/', views.apply_job, name='apply_job'),
]
