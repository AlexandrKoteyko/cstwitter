from django.shortcuts import render
from django.http import HttpResponse

def forum_view(request):
    #хтмл
    return render(request, "forum/forum.html")
