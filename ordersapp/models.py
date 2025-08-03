from django.db import models, transaction
from django.utils import timezone
from django.core.exceptions import ValidationError

# Product category options for dropdown selection
CATEGORY_CHOICES = [
    ('laptop', 'Laptop'),
    ('mobile', 'Mobile'),
    ('tablet', 'Tablet'),
    ('accessories', 'Accessories'),
    ('other', 'Other'),
]

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='laptop')
    brand = models.CharField(max_length=50, blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    product = models.ForeignKey('Product', on_delete=models.CASCADE)# Linked product (ForeignKey)
    quantity = models.PositiveIntegerField()
    order_no = models.CharField(max_length=20, unique=True, blank=True, editable=False)   # Auto-generated order number
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        super().clean()
           # Check if ordered quantity is available in stock
        if self.quantity > self.product.stock:
            raise ValidationError("Not enough stock available.")

    def save(self, *args, **kwargs):
        self.full_clean()  # Validate before saving

        is_new = self.pk is None  # Check if order is being created for the first time

        if not self.order_no:
            with transaction.atomic():
                today = timezone.now().date()
                date_str = today.strftime('%Y%m%d')
                count = Order.objects.select_for_update().filter(created_at__date=today).count() + 1
                self.order_no = f"ORD-{date_str}-{count:04d}"

        super().save(*args, **kwargs)

        if is_new:
            self.product.stock -= self.quantity
            self.product.save()

    def __str__(self):
        return self.order_no or f"Order #{self.pk}"

    class Meta:
        ordering = ['-created_at']
