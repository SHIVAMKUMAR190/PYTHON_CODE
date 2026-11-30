


# i created this file




from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'INDEX.HTML')

def analyze(request):
    # Form se text aur checkbox ki value lena
    djtext = request.GET.get('text', 'default')
    removepunc = request.GET.get('removepunc', 'off')
    print(djtext)

    # Agar checkbox tick hai to punctuation hatana
    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = ""
        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char
        
        params = {'purpose': 'Removed Punctuations', 'analyzed_text': analyzed}
        return render(request, 'analyze.html', params)
    else:
        return HttpResponse("Error: Please tick the Remove Punctuations checkbox!")