from django .urls import path
from . import views

urlpatterns = [
    # Category URLs
    
    path('categories/', views.category_list),
    path('categories/<int:pk>/', views.category_detail),
    path('categories/create/', views.create_category),
    path('categories/<int:pk>/update/', views.update_category),
    path('categories/<int:pk>/delete/', views.delete_category),
    
    
    
    # Product URLs
    path('products/', views.product_list),
    path('products/<int:pk>/', views.product_detail),
    path('products/create/', views.create_product),
    path('products/<int:pk>/update/', views.update_product),
    path('products/<int:pk>/delete/', views.delete_product)
] 