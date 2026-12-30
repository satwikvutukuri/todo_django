from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    tasks = Task.objects.filter(is_complted=False).order_by('-modified_at')
    context = {
        'tasks': tasks
    }
    return render(request, 'home.html', context)