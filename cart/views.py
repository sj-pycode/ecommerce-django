from django.shortcuts import render, redirect, get_object_or_404
from .models import Cart
from product.models import Product
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    cart_items, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_items.quantity += quantity
    else:
        cart_items.quantity = quantity

    if cart_items.quantity > product.prdt_stock:
        cart_items.quantity = product.prdt_stock    
    cart_items.save()  

    return redirect('cart_page')

@login_required
def cart_page(request):
    cart_items = Cart.objects.filter(user=request.user)
    total = 0
    for items in cart_items:
        total += items.total_price()

    return render(request, 'cart.html', {'cart_items': cart_items, 'total':total})

@login_required
def remove_cart(request, id):
    items = get_object_or_404(Cart, id=id,user=request.user)
    if items.quantity>1:
        items.quantity-=1
        items.save()
    else:

        items.delete()
    return redirect('cart_page')