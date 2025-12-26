from django.shortcuts import render
from .models import Beauty, Product, About, Customers, Get
# Create your views here.
def index(request):
    title='home'
    beauty=Beauty.objects.all()
    product=Product.objects.all()
    about=About.objects.all().first()
    customers=Customers.objects.all()
    get=Get.objects.all().first()
    malumotlar={
        'title':title,
        'beauty':beauty,
        'product':product,
        'about':about,
        'customers':customers,
        'get':get
    }
    return render(request,'index.html',context=malumotlar)
def about(request):
    title='about'
    about = About.objects.all().first()
    malumotlar={
        'title':title,
        'about':about
    }
    return render(request,'about.html',context=malumotlar)
def contact(request):
    title='contact'
    get = Get.objects.all().first()
    malumotlar={
        'title':title,
        'get':get
    }
    return render(request,'contact.html',context=malumotlar)
def client(request):
    title='client'
    return render(request,'client.html',context={'title':title})
def product(request):
    title='product'
    return render(request,'product.html',context={'title':title})

def detail(request,id):
    title= 'detail'
    product=Product.objects.get(id=id)
    return render(request,'detail.html',context={'title':title,'p':product})