from django.shortcuts import render

from mainapp.models import ProductCategory, Product


def index(request):
    context = {
        'title': 'Geekshop'
    }
    return render(request, 'mainapp/index.html', context)


def products(request):
    context = {
        'title': 'Geekshop - Каталог',
        'categories': ProductCategory.objects.all(),
        'products': Product.objects.all()
    }
    return render(request, 'mainapp/products.html', context)


def product_detail(request, id):
    context = {
        'title': 'Geekshop - Продукт',
        'product': Product.objects.get(id=id)
    }
    return render(request, 'mainapp/product_detail.html', context)
