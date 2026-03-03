from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.


def one(req):
    return HttpResponse("hello")

def home(req):
    return render(req, 'home.html')    


def about(req):
    return render(req, 'about.html')  