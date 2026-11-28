from django.shortcuts import render, redirect
from  cart.models import Cart
from orders.models import Order
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def checkout(request):
    if request.method=="POST":
        address = request.POST.get('address')
        payment_method = request.POST.get('payment_method')
        
        #Store In Session
        request.session['address']= address
        request.session['payment_method'] = payment_method

        if payment_method == 'ONLINE':
            return redirect('payment_page')
        elif payment_method == 'COD':
            return redirect('create_order')
        
    return render(request, 'orders/checkout.html')







# def place_order(request):
#     cart_items = Cart.objects.filter(user=request.user)

#     if request.method=="POST":
#         address = request.POST.get('address')

#         for item in cart_items:

#             if item.quantity > item.product.prdt_stock:
#                 return redirect('cart_page')
            
#             Order.objects.create(
#                 user = request.user,
#                 product = item.product,
#                 quantity = item.quantity,
#                 address = address
#             )
            

#             item.product.prdt_stock -= item.quantity
#             item.product.save()
#         cart_items.delete()
#         return redirect('order_page')
#     return render(request, 'orders/checkout.html')


@login_required
def create_order(request):
    

    cart_items = Cart.objects.filter(user=request.user)

    address = request.session.get('address')
    payment_method = request.session.get('payment_method')
    
    

    if not payment_method:
        return redirect('checkout')

    for item in cart_items:

        if item.quantity > item.product.prdt_stock:
            return redirect('cart_page')

        Order.objects.create(
            user=request.user,
            product=item.product,
            quantity=item.quantity,
            address=address,
            payment_method=payment_method,
            payment_status='SUCCESS'
        )

        item.product.prdt_stock -= item.quantity
        item.product.save()

    cart_items.delete()

    # remove ONLY custom session keys
    request.session.pop('address', None)
    request.session.pop('payment_method', None)
    request.session.pop('payment_success', None)

    return redirect('order_page')


@ login_required
def order_page(request):
    return render(request, 'orders/order.html')