from django.shortcuts import render , HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("This is the data... for the admin view")

def paths(request):
    return HttpResponse("Hy there this is a path view")