
from django.db import models
from django.contrib.auth.models import User


# Customizing Clothes model for tailor bookings
class CustomizingClothes(models.Model):
    username = models.CharField(max_length=150)
    email = models.EmailField()
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Customizing Clothes'
        verbose_name_plural = 'Customizing Clothes'

    def __str__(self):
        return f"{self.username} - {self.email}"

    class Meta:
        verbose_name = 'Customizing Clothes'
        verbose_name_plural = 'Customizing Clothes'

    def __str__(self):
        return f"{self.username} - {self.email}"

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

class RentalProduct(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    rent_price_per_day = models.DecimalField(max_digits=8, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=8, decimal_places=2)
    availability_status = models.BooleanField(default=True)
    def __str__(self):
        return self.title

class RentalImage(models.Model):
    product = models.ForeignKey(RentalProduct, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='rental_images/')
    def __str__(self):
        return f"Image for {self.product.title}"

class RentalBooking(models.Model):
    STATUS_CHOICES = [
        ('reserved', 'Reserved'),
        ('active', 'Active'),
        ('returned', 'Returned'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rental_bookings')
    product = models.ForeignKey(RentalProduct, on_delete=models.CASCADE, related_name='bookings')
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='reserved')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.title} booking by {self.user.username} ({self.start_date} to {self.end_date})"

    def clean(self):
        # Prevent double booking
        overlapping = RentalBooking.objects.filter(
            product=self.product,
            status__in=['reserved', 'active'],
            end_date__gte=self.start_date,
            start_date__lte=self.end_date
        ).exclude(pk=self.pk)
        if overlapping.exists():
            from django.core.exceptions import ValidationError
            raise ValidationError('This product is already booked for the selected dates.')
from django.db import models
from django.contrib.auth.models import User

class Booking(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings', verbose_name='User')
    username = models.CharField(max_length=150, verbose_name='Username')
    email = models.EmailField(verbose_name='Email (Gmail)', default="")
    address = models.TextField(verbose_name='Address', default="")
    product_name = models.CharField(max_length=255, verbose_name='Product Name')
    rental_date = models.DateField(verbose_name='Rent Date')
    return_date = models.DateField(verbose_name='Return Date')
    status = models.CharField(max_length=50, default='pending', verbose_name='Status')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')

    class Meta:
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'

    def __str__(self):
        return f"{self.username} - {self.product_name} ({self.rental_date})"

class SellItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sell_items', null=True, blank=True)
    item_name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='sell_items/', null=True, blank=True)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        username = self.user.username if self.user else "Anonymous"
        return f"{username} - {self.item_name}"
