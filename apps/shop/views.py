from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Category, Product
from .seriliazers import CategorySeriliazer, ProductSeriliazer

@api_view(['GET'])
def category_list(request):
    categories = Category.objects.all()
    seriliazer = CategorySeriliazer(categories, many=True)
    return Response(seriliazer.data)

@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    seriliazer = ProductSeriliazer(products, many=True)
    return Response(seriliazer.data)

@api_view(['GET'])
def category_detail(request , pk):
    category = category.objects.get(pk=pk)
    seriliazer = CategorySeriliazer(category)
    return Response(seriliazer.data)

@api_view(['GET'])
def product_detail(request , pk):
    product = Product.objects.get(pk=pk)
    seriliazer = ProductSeriliazer(product)
    return Response(seriliazer.data)

@api_view(['POST'])
def create_category(request):
    seriliazer = CategorySeriliazer(data=request.data)
    
    if seriliazer.is_valid():
        seriliazer.save()
        return Response(seriliazer.data)
    return Response(seriliazer.errors)

@api_view(['POST'])
def create_product(request):
    seriliazer = ProductSeriliazer(data=request.data)

    if seriliazer.is_valid():
        seriliazer.save()
        return Response(seriliazer.data)
    return Response(seriliazer.errors)


@api_view(['PUT'])
def update_category(request, pk):
    category = Category.objects.get(pk=pk)
    seriliazer = CategorySeriliazer(category, data=request.data)

    if seriliazer.is_valid():
        seriliazer.save()
        return Response(seriliazer.data)
    return Response(seriliazer.errors)

@api_view(['PUT'])  
def update_product(request,pk):
    product = Product.objects.get(pk=pk)
    seriliazer = ProductSeriliazer(product, data=request.data)

    if seriliazer.is_valid():
        seriliazer.save()
        return Response(seriliazer.data)
    return Response(seriliazer.errors)

@api_view(['DELETE'])
def delete_category(request , pk ):
    category = Category.objects.get(pk = pk)
    category.delete()
    return Response({ 'message': 'DELETED'})

@api_view(['DELETE'])
def delete_product(request , pk ):
    product = Product.objects.get(pk = pk)
    product.delete()
    return Response({ 'message': 'DELETED'})


