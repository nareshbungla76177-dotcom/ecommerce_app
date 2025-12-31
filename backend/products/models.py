from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from django.core.validators import MinValueValidator
from decimal import Decimal


class ProductQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_deleted=False, is_active=True)

    def deleted(self):
        return self.filter(is_deleted=True)

    def out_of_stock(self):
        return self.filter(quantity__lte=0)


class Product(models.Model):
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name = models.CharField(max_length=200)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))]
    )

    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)]
    )

    description = models.TextField()
    raw_material = models.CharField(max_length=255, blank=True, null=True)

    is_active = models.BooleanField(default=True)        # out of stock toggle
    is_deleted = models.BooleanField(default=False)      # soft delete
    deleted_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = ProductQuerySet.as_manager()

    # ---------- METHODS ----------

    def soft_delete(self):
        """Seller delete → 30 days restore only by admin"""
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()

    def restore(self):
        """Admin only"""
        self.is_deleted = False
        self.deleted_at = None
        self.save()

    def hard_delete_if_expired(self):
        """Auto delete after 30 days"""
        if self.is_deleted and self.deleted_at:
            if timezone.now() >= self.deleted_at + timedelta(days=30):
                self.delete()

    def __str__(self):
        return f"{self.name} ({'DELETED' if self.is_deleted else 'ACTIVE'})"


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(upload_to="product_images/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} Image"