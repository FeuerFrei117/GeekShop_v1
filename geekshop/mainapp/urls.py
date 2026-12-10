from django.urls import path

from mainapp.views import products, product_detail

app_name = 'mainapp'
urlpatterns = [
    path('', products, name='products'),
    path('product_detail/<int:id>/', product_detail, name='product_detail')
]
