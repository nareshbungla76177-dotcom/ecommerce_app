from django.contrib import admin
from .models import Product, ProductImage


# ------- Product Images inline table -------
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 0


# --------- Product Admin Panel ------------
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "seller",
        "price",
        "quantity",
        "is_active",
        "is_deleted",
        "created_at",
    )

    list_filter = (
        "is_active",
        "is_deleted",
        "created_at",
    )

    search_fields = (
        "name",
        "seller__username",
    )

    ordering = ("-created_at",)

    inlines = [ProductImageInline]


admin.site.register(Product, ProductAdmin)
admin.site.register(ProductImage)