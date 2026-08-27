from django.shortcuts import render,HttpResponse,get_object_or_404,redirect
from django.contrib import messages
from .models import Task


# Create your views here.
def home(request):
    if request.method=="POST":
        title=request.POST.get("title")
        description=request.POST.get("description")
        task = Task(
            title=title,
            description=description
        )
        task.save()
        messages.success(request,"Your Task has been submitted Succesfully!!")
    return render(request,"home.html")

    

def about(request):
    return render(request,'about.html')

def tasks(request):
    alltasks= Task.objects.all()
    context = {"tasks":alltasks}
    return render(request,'tasks.html',context)

def contact(request):
    return render(request,'contact.html')

def complete_task(request,task_id):
    task=get_object_or_404(Task,id=task_id)
    task.status="completed"
    task.save()
    return redirect("tasks")
    
    

def delete_task(request,task_id):
    task=get_object_or_404(Task,id=task_id)
    task.delete()
    return redirect("tasks")