import json
from django.core.management.base import BaseCommand

from authapp.models import User
from mainapp.models import Product, ProductCategory


# чтение JSON файлов
def load_from_json(file_name):
    with open(file_name, mode='r', encoding='utf-8') as infile:
        return json.load(infile)


class Command(BaseCommand):
    def handle(self, *args, **options):
        Product.objects.all().delete()
        ProductCategory.objects.all().delete()

        categories = load_from_json('mainapp/fixtures/categories.json')
        for category in categories:
            category['fields']['id'] = category['pk']
            new_category = ProductCategory(**category['fields'])
            new_category.save()

        products = load_from_json('mainapp/fixtures/products.json')
        for product in products:
            product['fields']['category'] = ProductCategory.objects.get(id=product['fields']['category'])
            new_product = Product(**product['fields'])
            new_product.save()

        users = load_from_json('mainapp/fixtures/users.json')
        for user in users:
            user['fields']['id'] = user['pk']
            del user['fields']['groups']
            del user['fields']['user_permissions']
            new_user = User(**user['fields'])
            new_user.save()
