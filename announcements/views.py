from django.shortcuts import render

def announcements_view(request):
    #хтмл
    return render(request, "announcements/announcements.html")
