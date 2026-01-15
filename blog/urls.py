from django.urls import path
from blog.views import index, about, contact, client, products, detail, ProductCreate
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('about', about, name='about'),
    path('contact', contact, name='contact'),
    path('client', client, name='client'),
    path('products', products, name='products'),
    path('detail/<int:id>', detail, name='detail'),
    path('products/create/', ProductCreate.as_view(), name='create'),
    path('delete/<int:id>/', views.product_delete, name='delete'),
    path('product/<int:id>/update/', views.product_update, name='product_update'),
    path('detail/<int:id>/', detail, name='product_detail'),
]