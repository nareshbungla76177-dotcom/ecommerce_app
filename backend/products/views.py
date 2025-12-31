from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product


# ---------- PRODUCT LIST + SORTING ----------
@login_required
def product_list(request):

    products = Product.objects.filter(
        seller=request.user,
        is_deleted=False
    )

    # ---- sorting ----
    sort = request.GET.get("sort")

    if sort == "new":
        products = products.order_by("-created_at")
    elif sort == "old":
        products = products.order_by("created_at")
    elif sort == "price_low":
        products = products.order_by("price")
    elif sort == "price_high":
        products = products.order_by("-price")
    elif sort == "az":
        products = products.order_by("name")
    elif sort == "za":
        products = products.order_by("-name")
    else:
        # default = latest first
        products = products.order_by("-created_at")

    return render(request, "seller/product_list.html", {"products": products})


# ---------- PRODUCT DETAIL ----------
@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if product.is_deleted and not request.user.is_superuser:
        messages.error(request, "This product is deleted.")
        return redirect("product_list")

    return render(request, "seller/product_detail.html", {"product": product})


# ---------- EDIT PRODUCT ----------
@login_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if product.seller != request.user and not request.user.is_superuser:
        messages.error(request, "Not allowed")
        return redirect("product_list")

    if request.method == "POST":
        try:
            product.name = request.POST.get("name").strip()
            product.price = float(request.POST.get("price"))
            product.quantity = int(request.POST.get("quantity"))
        except:
            messages.error(request, "Invalid price or quantity.")
            return redirect("product_edit", pk=product.pk)

        product.description = request.POST.get("description")
        product.raw_material = request.POST.get("raw_material")

        product.is_active = product.quantity > 0

        product.save()

        messages.success(request, "Product updated successfully.")
        return redirect("product_list")

    return render(request, "seller/product_edit.html", {"product": product})


# ---------- SOFT DELETE ----------
@login_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if product.seller != request.user and not request.user.is_superuser:
        messages.error(request, "Not allowed")
        return redirect("product_list")

    product.soft_delete()

    messages.warning(
        request,
        "Product moved to recycle bin. Admin can recover within 30 days."
    )

    return redirect("product_list")


# ---------- OUT OF STOCK ----------
@login_required
def mark_out_of_stock(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if product.seller != request.user and not request.user.is_superuser:
        return redirect("product_list")

    product.is_active = False
    product.quantity = 0
    product.save()

    return redirect("product_detail", pk=product.pk)


# ---------- ADMIN RESTORE ----------
@login_required
def admin_restore(request, pk):
    if not request.user.is_superuser:
        return redirect("product_list")

    product = get_object_or_404(Product, pk=pk)
    product.restore()

    return redirect("product_detail", pk=product.pk)


# ---------- ADMIN PERMANENT DELETE ----------
@login_required
def admin_hard_delete(request, pk):
    if not request.user.is_superuser:
        return redirect("product_list")

    product = get_object_or_404(Product, pk=pk)
    product.delete()

    return redirect("product_list")