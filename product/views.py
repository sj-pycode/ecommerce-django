from django.shortcuts import render, get_object_or_404
from .models import Product
from django.db.models import Q
# Create your views here.

def home(request):

    query = request.GET.get('q')

    products = Product.objects.all()

    if query:

        normalized_query = query.replace(
            " ",
            ""
        ).lower()

        filtered_products = []

        for product in products:

            product_name = product.prdt_name.replace(
                " ",
                ""
            ).lower()

            category_name = product.Category.name.replace(
                " ",
                ""
            ).lower()

            if (
                normalized_query in product_name
                or
                normalized_query in category_name
            ):

                filtered_products.append(product)

        products = filtered_products
    else:
        print("Sorry no Product there")
    return render(
        request,
        'home.html',
        {'products': products}
    )
def product_detail(request, id):
    product = get_object_or_404(Product ,id=id)

    return render(request, 'product_detail.html', {'product':product})

