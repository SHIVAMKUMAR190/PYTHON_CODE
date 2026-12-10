
# Create your views here.
from math import ceil
from django.http import HttpResponse
from django.shortcuts import render
from .models import Product

def index(request):
    products = Product.objects.all()
    n = len(products)
    nSlides = n // 4 + ceil((n / 4) - (n // 4))
    params = {
        'no_of_slides': nSlides,
        'range': range(1, nSlides),
        'product': products,
    }
    return render(request, 'shop/index.html', params)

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