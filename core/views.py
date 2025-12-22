from django.shortcuts import render

def home_view(request):
    #хтмл
    return render(request, "core/core.html")
