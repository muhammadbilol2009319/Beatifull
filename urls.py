from django.urls import path
from blog.views import *
urlpatterns = [
    path('',index,name='index'),
    path('about',about,name='about'),
    path('contact',contact,name='contact'),
    path('clients',clients,name='clients'),
    path('products',products,name='products'),
]