from django.shortcuts import render

def gallery_view(request):
    #хтмл...
    return render(request, "gallery/gallery.html")