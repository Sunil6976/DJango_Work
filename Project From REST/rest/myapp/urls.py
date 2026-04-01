from django.urls import path,include
from myapp.views import *
from rest_framework import routers

router=routers.DefaultRouter()
router.register('user',UserViewset)
router.register('category',CategoryViewset)
router.register('product',ProductViewset)
router.register('address',AddressViewSet,basename='address')
router.register('carts',CartViewSet,basename='carts')
router.register('orders',OrderViewSet,basename='orders')

urlpatterns=[
    path('',include(router.urls)),
    path('payment',payment,name='payment'),
    path('create_order',create_order,name='create_order')
]