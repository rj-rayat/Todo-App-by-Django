from django.shortcuts import render

from todos.models import Todo

def home(request):
    tasks = Todo.objects.filter(isComplete = False).order_by('updated_at')
    completed_task = Todo.objects.filter(isComplete= True).order_by('updated_at');

    context = {
        'tasks' : tasks,
        'completed_task':completed_task
    }
    return render(request, 'index.html', context)