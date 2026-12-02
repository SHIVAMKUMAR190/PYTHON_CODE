


# i created this file



from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return render(request, 'INDEX.HTML')


def analyze(request):
    if request.method == 'POST':
        data = request.POST
    else:
        data = request.GET

    djtext = data.get('text', '')
    removepunc = data.get('removepunc', 'off')
    fullcaps = data.get('fullcaps', 'off')
    newlineremover = data.get('newlineremover', 'off')
    extraspaceremover = data.get('extraspaceremover', 'off')
    charcount = data.get('charcount', 'off')

    purpose_list = []

    if removepunc == "on":
        punctuations = r'''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        temp = ""
        for ch in djtext:
            if ch not in punctuations:
                temp = temp + ch
        djtext = temp
        purpose_list.append("Removed Punctuations")

    if fullcaps == "on":
        djtext = djtext.upper()
        purpose_list.append("Changed to Uppercase")

    if newlineremover == "on":
        temp = ""
        for ch in djtext:
            if ch != "\n" and ch != "\r":
                temp = temp + ch
        djtext = temp
        purpose_list.append("Removed New Lines")

    if extraspaceremover == "on":
        temp = ""
        for i in range(len(djtext)):
            if not (djtext[i] == " " and i + 1 < len(djtext) and djtext[i + 1] == " "):
                temp = temp + djtext[i]
        djtext = temp
        purpose_list.append("Removed Extra Spaces")

    if charcount == "on":
        total = len(djtext)
        djtext = djtext + "\n\nTotal Characters: " + str(total)
        purpose_list.append("Counted Characters")

    if len(purpose_list) == 0:
        return HttpResponse("Error: Please select at least one operation and try again.")

    context = {
        'purpose': ', '.join(purpose_list),
        'analyzed_text': djtext
    }
    return render(request, 'analyze.html', context)