from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Job(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    company=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    posted_by=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
class Application(models.Model):
    job=models.ForeignKey(Job,on_delete=models.CASCADE)
    applicant=models.ForeignKey(User,on_delete=models.CASCADE)
    cover_letter=models.TextField()
    applied_at=models.DateTimeField(auto_now_add=True)







