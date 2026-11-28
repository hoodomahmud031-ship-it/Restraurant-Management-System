from django.shortcuts import render
from .models import MenuItem

def home(request):
    return render(request, 'restraurant/home.html')


def menu(request):
    items = MenuItem.objects.filter(available=True)

    return render(request, 'restraurant/menu.html', {
        'items': items
    })