from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from .models import Product
from rest_framework.response import Response


@api_view(['POST'])
def product_create(request):

    title = request.data.get('title')
    desc = request.data.get('desc')
    price = request.data.get('price')

    product = Product.objects.create(
        title=title,
        desc=desc,
        price=price
    )

    product.save()

    return Response(
        {
            'msg': 'Product created',
            'status_code': status.HTTP_201_CREATED
        }
    )


@api_view(['GET'])
def product_list(request):

    products = Product.objects.all()

    products_list = []

    for product in products:

        products_list.append({
            'id': product.id,
            'title': product.title,
            'desc': product.desc,
            'price': product.price
        })

    return Response(
        {
            'product': products_list,
            'status_code': status.HTTP_200_OK
        }
    )


@api_view(['GET'])
def product_detail(request, pk):

    product = Product.objects.get(
        id=pk
    )

    return Response(
        {
            'id': product.id,
            'title': product.title,
            'desc': product.desc,
            'price': product.price
        }
    )


@api_view(['PUT'])
def product_update(request, pk):

    product = Product.objects.get(
        id=pk
    )

    product.title = request.data.get('title')
    product.desc = request.data.get('desc')
    product.price = request.data.get('price')

    product.save()

    return Response(
        {
            'msg': 'Product updated',
            'status_code': status.HTTP_200_OK
        }
    )


@api_view(['DELETE'])
def product_delete(request, pk):

    product = Product.objects.get(
        id=pk
    )

    product.delete()

    return Response(
        {
            'msg': 'Product deleted',
            'status_code': status.HTTP_204_NO_CONTENT
        }
    )


@api_view(['GET'])
def product_search(request):

    query = request.GET.get('q')

    products = Product.objects.filter(
        title__icontains=query
    )

    products_list = []

    for product in products:

        products_list.append({
            'id': product.id,
            'title': product.title,
            'desc': product.desc,
            'price': product.price
        })

    return Response(
        {
            'product': products_list,
            'status_code': status.HTTP_200_OK
        }
    )