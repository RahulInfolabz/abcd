from django.db import models
from django.utils.safestring import mark_safe


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=60)
    desc = models.TextField()
    image = models.ImageField(upload_to="Category")
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def CategoryImage(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))

class Product(models.Model):
    name = models.CharField(max_length=60)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.FloatField()
    image = models.ImageField(upload_to="Products")
    qty = models.IntegerField()
    desc = models.TextField()
    timestamp = models.DateTimeField(auto_now=True)

    def ProductImage(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))