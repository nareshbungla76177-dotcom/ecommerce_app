from django.http import HttpResponse

def orders_test(request):
    return HttpResponse("Orders app working")