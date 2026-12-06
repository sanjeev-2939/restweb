from django.shortcuts import render


def home(request):
    return render(request, 'restweb/index.html')


def menu(request):
    return render(request, 'restweb/menu.html')


def administration(request):
    return render(request, 'restweb/administration.html')


def contact(request):
    return render(request, 'restweb/contact.html')
