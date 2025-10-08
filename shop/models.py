from django.db import models
from django.utils import timezone
from decimal import Decimal
class Product(models.Model):
    name=models.CharField(max_length=255)
    price=models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    stock=models.IntegerField(default=0)
    def __str__(self):
        return self.name
class Sale(models.Model):
    created_at=models.DateTimeField(default=timezone.now)
    total=models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
class SaleItem(models.Model):
    sale=models.ForeignKey(Sale, on_delete=models.CASCADE, related_name='items')
    product=models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity=models.IntegerField()
    price=models.DecimalField(max_digits=12, decimal_places=2)
    def save(self,*args,**kwargs):
        if self.pk is None:
            self.product.stock-=self.quantity
            self.product.save()
        super().save(*args,**kwargs)
