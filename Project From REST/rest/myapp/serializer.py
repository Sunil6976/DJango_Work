from myapp.models import *
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','email']

    def create(self, validated_data):
        user=User.objects.create_user(**validated_data)
        return user
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__'


class ProductSerializer(serializers.ModelSerializer):
    category=CategorySerializer(read_only=True)
    category_id=serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(),source='category',write_only=True)
    class Meta:
        model=Products
        fields="__all__"

class AddressSerializer(serializers.ModelSerializer):
    user=UserSerializer(read_only=True)
    class Meta:
        model=Address
        fields="__all__"


class CartSerializer(serializers.ModelSerializer):
    user=UserSerializer(read_only=True)
    product=ProductSerializer(read_only=True)
    product_id=serializers.PrimaryKeyRelatedField(queryset=Products.objects.all(),source='product',write_only=True)
    class Meta:
        model=AddtoCart
        fields='__all__'


class OrderDetailSerializer(serializers.ModelSerializer):
    product=ProductSerializer(read_only=True)
    product_id=serializers.PrimaryKeyRelatedField(queryset=Products.objects.all(),source='product',write_only=True)
    total=serializers.SerializerMethodField()
    class Meta:
        model=OrderDetail
        fields="__all__"

    def get_total(self,obj):
        return obj.qty * obj.price
    

class OrderSerializer(serializers.ModelSerializer):
    details=OrderDetailSerializer(many=True,read_only=True)
    address=AddressSerializer(read_only=True)
    address_id=serializers.PrimaryKeyRelatedField(queryset=Address.objects.all(),source='address',write_only=True)
    class Meta:
        model=Order
        fields="__all__"

        read_only_fields = [
            'order_id',
            'pay_id',
            'receipt_no',
            'amount',
            'status',
            'time'
        ]

