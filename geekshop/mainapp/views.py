import json
import os

from django.shortcuts import render


MODULE_DIR = os.path.dirname(__file__)


def index(request):
    context = {
        'title': 'Geekshop'
    }
    return render(request, 'mainapp/index.html', context)


def products(request):
    file_path = os.path.join(MODULE_DIR, 'fixtures/goods.json')
    with open(file_path, encoding='utf-8') as f:
        products = json.load(f)

    context = {
        'title': 'Geekshop - Каталог',
        'categories': ['Новинки', 'Одежда', 'Обувь', 'Аксессуары', 'Подарки'],
        'products': products
    }
    return render(request, 'mainapp/products.html', context)
