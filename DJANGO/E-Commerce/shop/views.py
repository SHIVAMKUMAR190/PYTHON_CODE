from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'shop/index.html')

def about(request):
    return render(request,'about/index.html')

def contact(request):
    return render(request,'contact/index.html')

def tracker(request):
    return render(request,'tracker/index.html')

def search(request):
    return HttpResponse("We are at search")

def productView(request, myid):
    return HttpResponse(f"We are at product view {myid}")

def checkout(request):
    return HttpResponse("We are at checkout")