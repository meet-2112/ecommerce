from django.db import models


class Product(models.Model):

    CATEGORY_CHOICES = [
        ('shoes', 'Shoes'),
        ('electronics', 'Electronics'),
        ('clothes', 'Clothes'),
        ('mobile', 'Mobile'),
    ]

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='electronics'
    )

    price = models.IntegerField()

    stock = models.IntegerField(
        default=0
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to="products/"
    )


    def __str__(self):
        return self.name