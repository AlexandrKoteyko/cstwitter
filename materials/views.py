from django.shortcuts import render

def portfolio_view(request):
    #мне кажется вьюшкки дольжны быть больше
    return render(request, "portfolio/portfolio.html")
