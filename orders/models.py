from django.db import models
from django.contrib.auth.models import User
from product.models import Product

# Create your models here.
class Order(models.Model):

    PAYMENT_CHOICE = (
        ('COD', 'Cash On Delivery'),
        ('ONLINE', 'Online Payment'),
    )
    PAYMENT_STATUS = (
        ('PENDING','Pending'),
        ('SUCCESS', 'Success'),
    )


    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.IntegerField()
    address = models.TextField(null=True, blank=True )

    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICE)

    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='PENDING')

    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    