from django import forms
from .models import FreelancerProfile

class FreelancerProfileForm(forms.ModelForm):
    class Meta:
        model = FreelancerProfile
        fields = ['name', 'education', 'dob', 'experience', 'skills', 'tech_stack']
