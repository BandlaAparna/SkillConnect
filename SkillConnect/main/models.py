from django.db import models

# ---------------------- JOB MODEL ----------------------

class Job(models.Model):
    title = models.CharField(max_length=100)
    pay_per_hour = models.DecimalField(max_digits=10, decimal_places=2)
    tech_stack = models.CharField(max_length=200)
    experience_level = models.CharField(max_length=50)
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.experience_level})"
