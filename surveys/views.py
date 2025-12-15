from django.shortcuts import render

def surveys(request):
    return render(request, 'surveys/surveys.html')