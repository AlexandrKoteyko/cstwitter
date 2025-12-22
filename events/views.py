from django.shortcuts import render

def events_view(request):
    #хтмл опять
    return render(request, "events/events.html")
