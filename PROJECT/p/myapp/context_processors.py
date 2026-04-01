from myapp.models import *

def cart_count(request):
    if request.user.is_authenticated:
        count = AddtoCart.objects.filter(user=request.user).count()
    else:
        count = 0
    return {'cart_count': count}