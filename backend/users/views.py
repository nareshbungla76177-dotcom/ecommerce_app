from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User
from products.models import Product


# -------------------------------
# USER APPLIES TO BECOME SELLER
# -------------------------------
@login_required
def become_seller(request):
    user = request.user

    # already a verified seller → send to dashboard
    if user.role == "seller" and user.is_seller_verified:
        return redirect("seller_dashboard")

    # already applied but still not verified → show pending page
    if user.role == "seller" and not user.is_seller_verified:
        return redirect("seller_pending")

    # buyer is submitting seller request
    if request.method == "POST":
        user.role = "seller"
        user.is_seller_verified = False   # admin will verify later
        user.save()

        messages.success(request, "Seller request submitted. Verification pending.")
        return redirect("seller_pending")

    # first time open → show apply page
    return render(request, "seller/apply.html")


# -------------------------------
# PAGE SHOWN UNTIL SELLER VERIFIED
# -------------------------------
@login_required
def seller_pending(request):
    return render(request, "seller/pending.html")


# -------------------------------
# MAIN SELLER DASHBOARD
# only verified sellers can open
# -------------------------------
@login_required
def seller_dashboard(request):
    user = request.user

    # not seller at all → go apply page
    if user.role != "seller":
        return redirect("become_seller")

    # seller but verification pending
    if not user.is_seller_verified:
        return redirect("seller_pending")

    return render(request, "seller/dashboard.html")


# -------------------------------
# ADD PRODUCT VIEW
# verified sellers only
# -------------------------------
@login_required
def add_product(request):

    # must be seller
    if request.user.role != "seller":
        return redirect("become_seller")

    # seller must be verified
    if not request.user.is_seller_verified:
        return redirect("seller_pending")

    # when form is submitted
    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")

        # basic validation
        if not name or not price:
            messages.error(request, "Name and price are required.")
            return redirect("add_product")

        # save product
        Product.objects.create(
            seller=request.user,
            name=name,
            price=price
        )

        messages.success(request, "Product added successfully.")
        return redirect("product_list")


    # otherwise show product form page
    return render(request, "seller/add_product.html")