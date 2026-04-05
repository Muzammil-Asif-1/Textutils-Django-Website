# I created this fucking profile

from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def analyze(request):
    djtext = request.POST.get('text', '')

    removepunc = request.POST.get('removepunc') == "on"
    fullcaps = request.POST.get('fullcaps') == "on"
    newlineremover = request.POST.get('newlineremover') == "on"
    extraspaceremover = request.POST.get('extraspaceremover') == "on"
    charcount = request.POST.get('charcount') == "on"

    analyzed = djtext
    purpose = []

    if removepunc:
        punctuations = '''.,?!;:—-()[]{'}".../\*&@#%$^_|~¶§⁂‽'''
        analyzed = "".join(char for char in analyzed if char not in punctuations)
        purpose.append("Removed Punctuation")

    if fullcaps:
        analyzed = analyzed.upper()
        purpose.append("Changed to Uppercase")

    if newlineremover:
        analyzed = analyzed.replace("\n", "").replace("\r", "")
        purpose.append("Removed New Lines")

    if extraspaceremover:
        analyzed = " ".join([word for word in analyzed.split(" ") if word != ""])
        purpose.append("Removed Extra Spaces")


    if charcount:
        count = len(analyzed.replace(" ", ""))
        return HttpResponse(f"Total characters: {count}")

    if not purpose:
        return HttpResponse("Error: Please select at least one option")

    params = {
        "purpose": ", ".join(purpose),
        "analyzed_text": analyzed
    }

    return render(request, "analyze.html", params)
