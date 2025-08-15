from django.shortcuts import render, get_object_or_404

# Create your views here.
from .models import Menu

def home(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def menu(request):
    menu_items = Menu.objects.all().order_by('name')
    return render(request, 'menu.html', {'menu_items': menu_items})
def display_menu_items(request,pk):
    menu_item = get_object_or_404(Menu, pk=pk)
    return render(request, 'menu_item.html', {'menu_item': menu_item})
def book(request):
    return render(request, 'book.html')
