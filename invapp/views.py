from django.shortcuts import render, redirect
from .models import Products
from .forms import ProductsForm
# Create your views here.
def index(request):
    return  render(request, 'index.html')
def products(request):
    context={}
    form =ProductsForm()
    myproducts=Products.objects.all()
    context['myproducts']=myproducts

    if request.method=='POST':
        '''SAVING A PRODUCT'''
        if 'save' in request.POST:
            form =ProductsForm(request.POST)
            if form.is_valid():
                form.save()
            """DELETING A PRODUCT"""
        elif 'delete' in request.POST:
            pk=request.POST.get('delete')
            product=Products.objects.get(id=pk)
            product.delete()
        elif 'edit' in request.POST:
            pk = request.POST.get('edit')
            product=Products.objects.get(id=pk)
            form = ProductsForm( instance=product)

    context['form'] = form
    return  render(request, 'product_list.html', context)

