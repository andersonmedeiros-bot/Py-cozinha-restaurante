from django.shortcuts import render
from .models import PortfolioItem


def item_list(request):
    items = PortfolioItem.objects.all()
    return render(request, "items/list.html", {"items": items})


