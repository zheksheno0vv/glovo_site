from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG', null=True, blank=True)
    ROLE_CHOICES = (
        ('клиент', 'клиент'),
        ('курьер', 'курьер'),
        ('владелец магазина', 'владелец магазина'),
        ('администратор', 'администратор'),
    )
    role = models.CharField(max_length=32, choices= ROLE_CHOICES, default='клиент')

    def __str__(self):
        return self.username


class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)


    def __str__(self):
        return self.category_name


class Store(models.Model):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='users')
    store_name = models.CharField(max_length=16)
    store_description = models.TextField()
    contact_info = PhoneNumberField(null=True,blank=True,region='KG')
    address = models.CharField(max_length=32)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category_image')
    store_image = models.ImageField(upload_to='store_image/')

    def __str__(self):
        return f'{self.owner}, {self.store_name}'

    def get_avg_rating(self):
        ratings = self.reviews_rating.all()
        if ratings.exists():
            return round(sum([i.stars for i in ratings]) / ratings.count(), 1)
        return 0

    def get_count_people(self):
        ratings = self.reviews_rating.all()
        if ratings.exists():
            if ratings.count() > 3:
                return '3+'
            return ratings.count()
        return 0


    def get_good_grade(self):
        ratings = self.reviews_rating.all()
        if ratings.exists():
            total_grade = 0
            for i in ratings:
                if i.stars > 3:
                    total_grade += 1
            return f'{(total_grade * 100) / ratings.count()}%'
        return '0%'


class Contact(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='contacts')
    title = models.CharField(max_length=32)
    contact_number = PhoneNumberField()
    social_network = models.URLField(null=True, blank=True)

    def __str__(self):
        return f'{self.store}, {self.title}'

class  Product(models.Model):
    product_name = models.CharField(max_length=32)
    product_description = models.TextField()
    price = models.PositiveSmallIntegerField(default=0)
    quantity = models.PositiveSmallIntegerField(default=1)
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='stores')
    created_date = models.DateField(auto_now=True)


    def __str__(self):
      return f'{self.product_name} - {self.price}'




class ProductPhotos(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='products')
    image = models.ImageField(upload_to='product_images/')

class Cart(models.Model):
    client_cart = models.ForeignKey(UserProfile,related_name='client_cart',on_delete=models.CASCADE)


    def __str__(self):
       return str(self.client_cart)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='cart', on_delete=models.CASCADE,)
    product_cart = models.ForeignKey(Product,related_name='product_cart',on_delete=models.CASCADE)
    quantity_cart =models.PositiveSmallIntegerField(default=1)


    def __str__(self):
        return str(self.product_cart)

class Order(models.Model):
    client_order = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='clients_user')
    products = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_product')
    STATUS_ORDER_CHOICES = [
     ('Ожидает обработки', 'Ожидает обработки'),
     ('В процессе доставки', 'В процессе доставки'),
      ('Доставлен', 'Доставлен'),
      ('Отменен', 'Отменен'),
]
    status_order = models.CharField(max_length=32, choices=STATUS_ORDER_CHOICES, default='Доставлен')
    delivery_address = models.CharField(max_length=32)
    courier = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='cour_user')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.client_order} - {self.delivery_address}'


class Courier(models.Model):
    user_cour = models.ForeignKey(UserProfile,  on_delete=models.CASCADE, related_name='user_courier')
    STATUS_CHOICES = (
     ('доступен', 'доступен'),
     ('занят', 'занят'),
    )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='доступен')
    current_order = models.CharField(max_length=32, null=True, blank=True)


    def __str__(self):
         return f'{self.user_cour} - {self.status}'

class Review(models.Model):
    client_profile = models.ForeignKey(UserProfile,  on_delete=models.CASCADE, related_name='review_user')
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='reviews_rating')
    stars = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
    created_date = models.DateField(auto_now=True)


    def __str__(self):
         return f'{self.client_profile} - {self.store}'



class ComboProduct(models.Model):
    combo_name = models.CharField(max_length=16)
    combo_description = models.TextField(null=True,blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='stores_product')
    combo_image = models.ImageField(upload_to='combo_images')

    def __str__(self):
       return self.combo_name

class ComboImage(models.Model):
    combo = models.ForeignKey(ComboProduct, on_delete=models.CASCADE, related_name='combos')
    combo_image = models.ImageField(upload_to='combo_image/', null=True, blank=True)



class CourierReview(models.Model):
    client_us = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    courier = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='courier_revieww')
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.courier} , {self.client_us}'
