from django.http import HttpResponse
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


def home(request):
    return HttpResponse("Ecommerce backend running successfully")


urlpatterns = [
    path("", home),
    path("admin/", admin.site.urls),

    path("users/", include("users.urls")),
    path("products/", include("products.urls")),
    path("orders/", include("orders.urls")),
]


# 👇 यह media files serve करेगा
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)