from django.urls import path
from blog.views import *
urlpatterns = [
    path('', index,name='index'),
    path('about', about,name='about'),
    path('contact', contact,name='contact'),
    path('client', client,name='client'),
    path('product', product,name='product'),
    path('detail/<int:id>', detail, name='detail')
]