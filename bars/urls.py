from django.urls import path, include
from .views import *
from rest_framework import routers


routers = routers.SimpleRouter()


urlpatterns = [
    path('', include(routers.urls)),
    path('store/', StoreListAPIView.as_view(), name='store_list'),
    path('store/<int:pk>/', StoreDetailAPIView.as_view(), name='store_detail'),
    path('store/create/', StoreCreateAPIView.as_view(), name='store_create'),
    path('store_list/', StoreEDITAPIView.as_view(), name='store_edit'),
    path('store_list/<int:pk>/', StoreEDITDetailAPIView.as_view(), name='store_list_edit'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('product/create/', ProductCreateAPIView.as_view(), name='product_create'),
    path('product/create/<int:pk>/', ProductEDITAPIView.as_view(), name='product_edit'),
    path('comboproduct/', ComboProductListAPIView.as_view(), name='combo_list'),
    path('comboproduct/<int:pk>/', ComboProductDetailAPIView.as_view(), name='combo_detail'),
    path('users/', UserProfileListAPIView.as_view(), name='users_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='users_detail'),
    path('contact/', ContactListAPIView.as_view(), name='contact_list'),
    path('contact/<int:pk>/', ContactDetailAPIView.as_view(), name='contact_detail'),

]