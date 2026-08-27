from django.shortcuts import render,HttpResponse
from home.models import Contact

# Create your views here.
def home(request):
    # return HttpResponse("this is my home page")
    context={"name":"Jazib","Course":"django"}
    return(render(request,"home.html", context))

def projects(request):
    # return HttpResponse("This is my first django project!!!!!!!!")
    return(render(request,"projects.html"))

def about(request):
    # return HttpResponse("Hello My name is Jazib")
    return(render(request,"about.html"))
def contact(request):
    # return HttpResponse("Hey you can contact me at sultanawanjazib@gmail.com")
    if request.method == "POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        phone=request.POST.get("phone")
        password=request.POST.get("password")
        desc=request.POST.get("textarea")
        # print(name,email,phone,password,desc)
        ins = Contact(name=name,email=email,phone=phone,password=password,desc=desc)
        ins.save()
        print("Data has been saved on the database")
        # return HttpResponse("Form submitted successfully")
    return(render(request,"contact.html"))