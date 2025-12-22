from django.shortcuts import render

def account_view(request):
    #хтмл
    return render(request, "accounts/account.html")
