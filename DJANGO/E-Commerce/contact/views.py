from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def index(request):
    submitted = False
    if request.method == "POST":
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        desc = request.POST.get('desc', '')
        submitted = True
    return render(request, 'contact/index.html', {'submitted': submitted})