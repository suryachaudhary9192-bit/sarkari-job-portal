from django.shortcuts import render
from .models import JobPost

def home(request):
    results = JobPost.objects.filter(category='Result').order_by('-created_at')
    admit_cards = JobPost.objects.filter(category='Admit Card').order_by('-created_at')
    latest_jobs = JobPost.objects.filter(category='Latest Job').order_by('-created_at')
    context = {
        'results': results,
        'admit_cards': admit_cards,
        'latest_jobs': latest_jobs
    }
    return render(request, 'index.html', context)