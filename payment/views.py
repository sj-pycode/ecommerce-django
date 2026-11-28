from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def payment_page(request):
    if request.method == "POST":

        #Fake Payment Success

        request.session['payment_success'] = True
        return redirect('create_order')
    return render(request, 'payment/payment.html')