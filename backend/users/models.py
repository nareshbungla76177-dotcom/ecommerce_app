from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = (
        ("buyer", "Buyer"),
        ("seller", "Seller"),
    )

    # default = buyer (यानी हर नया user buyer होगा)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="buyer")

    # seller बनने पर verification आवश्यक
    is_seller_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} ({self.role})"