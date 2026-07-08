from rest_framework import serializers

from .models import Category, Product 

class CategorySeriliazer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        
class ProductSeriliazer(serializers.ModelSerializer):
    class Meta:
        model  = Product
        fields = '__all__'
        
