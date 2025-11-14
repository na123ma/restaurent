from django.db import models

class MenuMaster(models.Model):
    item_id = models.IntegerField()
    item_name = models.CharField(max_length=50)
    item_desc = models.CharField(max_length=200)
    item_price = models.IntegerField()
    item_image = models.ImageField(upload_to='images/', blank=True, null=True)  

    def __str__(self):
        return self.item_name
class CatogoryMaster(models.Model):
    catogory_id = models.IntegerField()
    catogory_name = models.CharField(max_length=50)

    def __str__(self):
        return self.catogory_name

from django.db import models
from django.contrib.auth.models import User

#Customers
class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.CharField()

    def __str__(self):
        return self.name


#Orders
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    DELIVERY_CHOICES = [
        ('pickup', 'Pickup'),
        ('delivery', 'Delivery'),
    ]

    order_id = models.AutoField(primary_key=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    order_time = models.DateTimeField(null=True, blank=True)
    delivery_type = models.CharField(max_length=20, choices=DELIVERY_CHOICES)

    def __str__(self):
        return f"Order #{self.order_id} - {self.customer.name}"
    
   

#Menu Items
# class Item(models.Model):
#     item_id = models.AutoField(primary_key=True)
#     item_name = models.CharField(max_length=100)
#     item_price = models.DecimalField(max_digits=8, decimal_places=2)

#     def __str__(self):
#         return self.item_name


#OrderItems
class OrderItem(models.Model):
    order_item_id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    item = models.ForeignKey(MenuMaster, on_delete=models.CASCADE)
    qty = models.PositiveIntegerField()
    special_instructions = models.CharField(blank=True, null=True)

    def __str__(self):
        return f"{self.item.item_name} (x{self.qty})"


#staff master
class StaffMaster(models.Model):
    staff_id = models.IntegerField()
    staff_name = models.CharField(max_length=50)
    staff_role = models.CharField(max_length=100)
    staff_email = models.EmailField(max_length=25)
    staff_image = models.ImageField(upload_to='images/', blank=True, null=True)  

    def __str__(self):
        return self.staff_name