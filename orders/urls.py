from django.urls import path
from . import views

urlpatterns = [
    # path('place_order/', views.place_order, name='place_order'),
    # path('order_page/', views.order_page, name='order_page'),
    path('checkout/', views.checkout, name='checkout'),
    path('create_order/', views.create_order, name='create_order'),
    path('order_page/', views.order_page, name='order_page'),
]