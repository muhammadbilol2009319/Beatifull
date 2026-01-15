from django.shortcuts import render
from .models import Beauty, Product, About, Customers, Get
from django.views.generic import CreateView
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ProductForm
# Create your views here.
def index(request):
    title = 'home'
    beauty = Beauty.objects.all()
    product = Product.objects.all()
    about = About.objects.all().first()
    customers = Customers.objects.all()
    get = Get.objects.all().first()
    malumotlar = {
        'title': title,
        'beauty': beauty,
        'product': product,
        'about': about,
        'customers': customers,
        'get': get
    }
    return render(request, 'index.html', context=malumotlar)
def about(request):
    title = 'about'
    about = About.objects.all().first()
    malumotlar = {
        'title': title,
        'about': about
    }
    return render(request, 'about.html', context=malumotlar)
def contact(request):
    title = 'contact'
    get = Get.objects.all().first()
    malumotlar = {
        'title': title,
        'get': get
    }
    return render(request, 'contact.html', context=malumotlar)
def client(request):
    title = 'client'
    return render(request, 'client.html', context={'title':title})
def products(request):
    title = 'product'
    product = Product.objects.all()
    malumotlar = {
        'title': title,
        'product': product
    }
    return render(request, 'products.html', context=malumotlar)

def detail(request,id):
    title = 'detail'
    product = Product.objects.get(id=id)
    return render(request, 'detail.html', context={'title':title,'p':product})

class ProductCreate(CreateView):
    model = Product
    template_name = 'crud/create.html'
    success_url = '/'
    fields = ['name', 'img', 'text', 'price']

def product_delete(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('index')

    return render(request, 'product_delete.html', {'product': product})


def product_update(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_detail', id=product.id)
    else:
        form = ProductForm(instance=product)

    return render(request, 'product_update.html', {
        'form': form,
        'product': product
    })