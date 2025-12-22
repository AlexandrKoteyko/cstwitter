from django.shortcuts import render

def surveys_view(request):
    #хтмл
    return render(request, "surveys/surveys.html")