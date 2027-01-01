from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Task

# Create your views here.
def add_task(request):
    task = request.POST['task']
    Task.objects.create(task=task)
    return redirect('home')

def mark_as_done(request , task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = True
    task.save()
    return redirect('home')

def mark_as_undone(request , task_id):
    task = get_object_or_404(Task , id = task_id)
    task.is_completed = False
    task.save()
    return redirect('home')

def edit_task(request , task_id):
    get_task = get_object_or_404(Task , id = task_id)
    if request.method == 'POST':
        new_task = request.POST['task']
        get_task.task = new_task
        get_task.save()
        return redirect('home')
    else:
        context = {
            'get_task': get_task
        }
    return render(request , 'edit_task.html')

def delete_task(request , task_id):
    task = get_object_or_404(Task , id=task_id)
    task.delete()
    return redirect('home')
