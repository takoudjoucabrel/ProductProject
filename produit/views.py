from django.shortcuts import render, get_object_or_404
from . models import Product

def index(request):
    produits = Product.objects.all()
    context = {'produits':produits}
    return render(request, 'index.html', context)

def detail(request, id):
    produit = get_object_or_404(Product,id = id)
    context = {'produit':produit}
    return render(request, 'details.html', context)

def moi(request):
    return render(request, 'produit/register.html') 

