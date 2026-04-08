from django.shortcuts import render,redirect
from django.http import HttpResponse
from todo.models import Task
from django.shortcuts import get_object_or_404

def AddTasks(request):
    task=request.POST['task']
    Task.objects.create(task=task)
    return redirect('home')

def MarkAsDone(request,pk):
    task= get_object_or_404(Task,pk=pk)
    task.is_completed=True
    task.save()
    return redirect('home') 

def MarkAsUndone(request,pk):
    task= get_object_or_404(Task,pk=pk)
    task.is_completed=False
    task.save()
    return redirect('home')

def EditTask(request,pk):
    get_task= get_object_or_404(Task,pk=pk)
    if request.method=='POST':
        task=request.POST['task']  # task is the name of the input field in the edit_task.html
        get_task.task=task
        get_task.save()
        return redirect('home')
    else:
        context={
            'get_task':get_task
        }
        return render(request,'edit_task.html',context)
    

def DeleteTask(request,pk):
    task= get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect('home')


