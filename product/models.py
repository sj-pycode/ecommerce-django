from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
    
class Product(models.Model):
    Category = models.ForeignKey(Category, on_delete=models.CASCADE)

    prdt_name = models.CharField(max_length=100)
    prdt_description = models.TextField()
    prdt_price = models.FloatField()
    prdt_stock = models.IntegerField()
    prdt_image = models.ImageField(upload_to='product/')

    def __str__(self):
        return self.prdt_name
    
