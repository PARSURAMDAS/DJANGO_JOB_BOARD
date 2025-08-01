from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import Job, Application
from .forms import JobForm, ApplicationForm
def job_list(request):
    jobs = Job.objects.all()
    return render(request,'jobs/job_list.html',{'jobs':jobs})
@login_required
def post_job(request):
    if request.method == 'POST':
        form=JobForm(request.POST)
        if form.is_valid():
            job=form.save(commit=False)
            job.posted_by = request.user
            job.save()
            return redirect('job_list')
    else:
        form=JobForm()
    return render(request,'jobs/post_job.html',{'form':form})
            
                         
# Create your views here.
