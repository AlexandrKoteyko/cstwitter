from django.shortcuts import render
from django.contrib.auth.decorators import login_required

#голосование толлько для избранных
@login_required
def votes_view(request):
    #хтмл
    return render(request, "votes/votes.html")
