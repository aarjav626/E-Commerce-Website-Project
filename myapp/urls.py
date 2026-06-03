from django.contrib import admin
from django.urls import path
from . import views  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'), 
    path('search/', views.search_ProductItem, name='search-bar'), 

    path('product/<int:product_id>/', views.product_detail, name='product-detail'),

    path('cart/add/<int:product_id>/', views.add_to_cart, name='add-to-cart'),
    path('cart/', views.view_cart, name='view-cart'),

    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove-from-cart'),
    path('my-data/', views.display_table, name='display_table'),

    path('featured/', views.display_single_review, name='featured_review'),

    path('grouped/', views.display_grouped_reviews, name='grouped_reviews'),

    #path('product/<int:product_id>/', views.product_detail_view, name='product_detail_view'),

    #path('', views.index, name='index'),

    path('product/<int:product_id>/', views.product_detail_view, name='product_detail'),

]



