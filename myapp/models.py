from django.db import models

# Create your models here.
class Register(models.Model):
    name = models.CharField(max_length=100)
    contact = models.ImageField()
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    address = models.CharField(max_length=150)

    def __str__(self):
        return self.name
    

class Product(models.Model):
    CATEGORY_CHOICES = (
        ('fruit', 'Fruit'),
        ('vegetable', 'Vegetable'),
    )

    image = models.ImageField(upload_to="shop_image/")
    name = models.CharField(max_length=100)
    descriptions = models.CharField(max_length=150)
    price = models.IntegerField()
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='fruit'
    )
 
    def __str__(self):
        return self.name
    



    
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    message=models.CharField(max_length=180)

    def __str__ (self):
        return self.name

class Cart(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.product.name
    
class Chackout(models.Model):
    firstname = models.CharField(max_length=100, default='')  # <-- default added
    lastname = models.CharField(max_length=100, default='')
    companyname = models.CharField(max_length=100, blank=True)
    address = models.CharField(max_length=255, default='')
    city = models.CharField(max_length=100, default='')
    country = models.CharField(max_length=100, default='')
    pincode = models.IntegerField(default=0)
    mobile = models.IntegerField(default=0)
    email = models.EmailField(default='')
    create_account = models.BooleanField(default=False)  # <-- must have default
    ship_to_different_address = models.CharField(max_length=255, blank=True)
    notes = models.CharField(max_length=200, blank=True,null=True)


    def __str__(self):
        return self.firstname

class OrderItem(models.Model):
    checkout = models.ForeignKey(Chackout, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.FloatField()

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    