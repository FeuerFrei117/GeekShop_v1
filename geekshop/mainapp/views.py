from django.shortcuts import render


def index(request):
    context = {
        'title': 'Geekshop'
    }
    return render(request, 'mainapp/index.html', context)


def products(request):
    context = {
        'title': 'Geekshop - Каталог'
    }
    return render(request, 'mainapp/products.html', context)
