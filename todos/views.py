from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from django.template.context_processors import request
from .models import Todo

# Create your views here.
def addTask (request):
    task = request.POST['task']
    Todo.objects.create(task = task)
    return redirect('home');

def mark_as_done(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    task.isComplete = True;
    task.save();
    return redirect('home')

def mark_as_undone(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    task.isComplete = False;
    task.save()
    return redirect('home')

def editTask(request, pk):
    get_task = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        new_task = request.POST['task']
        get_task.task = new_task
        get_task.save()
        return redirect('home')
    else:
        context ={
            'get_task': get_task
        }
        return render(request, 'edit-task.html', context)
    

def deleteTask(request, pk):
    get_task = get_object_or_404(Todo, pk=pk)
    get_task.delete()
    return redirect('home')