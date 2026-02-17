from django.urls import path
from .views import *
from.import views


urlpatterns = [
    path('register/',view=reg,name='register'),

    path('login/',view=log,name='login'),

    path('cart/',view=cart,name='cart'),

    path('',view=index,name='index'),

    path('cart',view=cart,name='cart'),

    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

    path('plus-cart/<int:product_id>/', views.plus_cart, name='plus_cart'),

    path('minus-cart/<int:product_id>/', views.minus_cart, name='minus_cart'),

    path('remove-cart/<int:product_id>/', views.remove_cart, name='remove_cart'),

    path('chackout',view=chackout,name='chackout'),

    path('contact',view=contact,name='contact'),

    path('shop_detail',view=shopdetail,name='shop_detail'),
    
    path('search/',view=search_item,name='search_item'),

    path('testimonial',view=testimonial,name='testimonial'),
  
    path('shop/',view=shop,name='shop')
]