from django.urls import path

from .views import (
    product_create,
    product_list,
    product_detail,
    product_update,
    product_delete,
    product_search,
)


urlpatterns = [

    path(
        'create/',
        product_create
    ),

    path(
        'list/',
        product_list
    ),

    path(
        'detail/<int:pk>/',
        product_detail
    ),

    path(
        'update/<int:pk>/',
        product_update
    ),

    path(
        'delete/<int:pk>/',
        product_delete
    ),

    path(
        'search/',
        product_search
    ),

]