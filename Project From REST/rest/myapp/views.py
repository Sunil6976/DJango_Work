from itertools import product
from urllib import response

from django.shortcuts import render
from myapp.models import *
from myapp.serializer import *
from rest_framework.permissions import AllowAny,IsAdminUser,IsAuthenticated
from rest_framework.viewsets import ModelViewSet
import razorpay
from django.conf import settings
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
# Create your views here.
class UserViewset(ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer

    def get_permissions(self):
        if self.action=="list":
            permission_classes=[AllowAny]
        elif self.action=="create":
            permission_classes=[AllowAny]
        elif self.action=="retrieve":
            permission_classes=[AllowAny]
        elif self.action=='update':
            permission_classes=[AllowAny]
        elif self.action=='destroy':
            permission_classes=[AllowAny]
        elif self.action=="partial_update":
            permission_classes=[AllowAny]
        else:
            print(self.action)
            permission_classes=[IsAuthenticated]
        return[permission() for permission in permission_classes]
    

class CategoryViewset(ModelViewSet):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer

    def get_permissions(self):
        if self.action=='list':
            permission_classes=[AllowAny]
        elif self.action=='create':
            permission_classes=[AllowAny]
        elif self.action=='retrieve':
            permission_classes=[AllowAny]
        elif self.action=='destroy':
            permission_classes=[AllowAny]
        elif self.action=='update':
            permission_classes=[AllowAny]
        elif self.action=='partial_update':
            permission_classes=[AllowAny]
        else:
            print(self.action)
            permission_classes=[IsAuthenticated]
        return[permission() for permission in permission_classes]
    

class ProductViewset(ModelViewSet):
    queryset=Products.objects.all()
    serializer_class=ProductSerializer
    def get_permissions(self):
        if self.action=='list':
            permission_classes=[AllowAny]
        elif self.action=='create':
            permission_classes=[AllowAny]
        elif self.action=='retrieve':
            permission_classes=[AllowAny]
        elif self.action=='destroy':
            permission_classes=[AllowAny]
        elif self.action=='update':
            permission_classes=[AllowAny]
        elif self.action=='partial_update':
            permission_classes=[AllowAny]
        else:
            print(self.action)
            permission_classes=[IsAuthenticated]
        return[permission() for permission in permission_classes]
    

class AddressViewSet(ModelViewSet):
    serializer_class=AddressSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CartViewSet(ModelViewSet):
    serializer_class=CartSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return AddtoCart.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

        class Meta:
            unique_together = ['user', 'product']  #ek product ki jyada quntity h to row ek hi banayega


class OrderViewSet(ModelViewSet):
    serializer_class=OrderSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)
    

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order(request):
    client = razorpay.Client(auth=("rzp_test_S9di9WKIsbeZKe", "eGGEuhyKkZ7LJIEAPRKUnynO"))
    user=request.user          #ue current user nikalega
    #yha razor pay ke response ko store kiya gya h
    razorpay_order_id=request.data.get('razorpay_order_id')
    razorpay_payment_id=request.data.get('razorpay_payment_id')
    razorpay_signature=request.data.get('razorpay_signature')
    address_id=request.data.get('address_id')    #ye address id ko nikalega
    address=Address.objects.get(pk=address_id)    #ye address id ka pura data nikalega
    if not razorpay_order_id or not razorpay_payment_id or not razorpay_signature:
        return Response({'error':'payment data failed'})
    try:
            client.utility.verify_payment_signature({
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'razorpay_signature': razorpay_signature
            })
    except:
        return Response({'error': 'Payment verification failed'}, status=400)

    cart_item=AddtoCart.objects.filter(user=user)   #ye us login user ka cart nikalega
    if not cart_item.exists():
        return Response({'error':'cart is empty'})
    total_amount=0
    for item in cart_item:
        total_amount+=item.product.price * item.Qty
    
    #order create kr rha h yha
    order=Order.objects.create(user=user,order_id=razorpay_order_id,pay_id=razorpay_payment_id,receipt_no=razorpay_order_id,amount=total_amount,
    address=address)
    for item in cart_item:
        OrderDetail.objects.create(user=user,order=order,product=item.product,qty=item.Qty,price=item.product.price)
    cart_item.delete() 
    return Response({'msg':'order created succeessfully','pay_id':order.pay_id,'order_id':order.order_id})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def payment(request):
    user=request.user
    cart_item=AddtoCart.objects.filter(user=user)
    total_amount=0
    for item in cart_item:
        total_amount+=item.product.price * item.Qty

    try:
        client=razorpay.Client(auth=("rzp_test_S9di9WKIsbeZKe","eGGEuhyKkZ7LJIEAPRKUnynO"))
        razorpay_order = client.order.create({
            "amount": int(total_amount * 100),  # paisa me convert
            "currency": "INR",
            "receipt": f"receipt_{user.id}"
        })

        return Response({
            "razorpay_order_id": razorpay_order['id'],
            "amount": total_amount,
            "key": "rzp_test_S9di9WKIsbeZKe"  # frontend ko key bhejna
        })

    except Exception as e:
        return Response({"error": str(e)}, status=400)
