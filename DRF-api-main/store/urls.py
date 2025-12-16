from django.urls import path
from .views import *

urlpatterns = [
    # ---------------- CATEGORY ----------------
    # List all categories
    path('categories/', CategoryListView.as_view(), name="category_lists"),
    
    # Add a new category
    path('categories/add/', CategoryCreateView.as_view(), name="add_category"),
    
    # Retrieve single category
    path('categories/<int:pk>/', CategoryRetrieveView.as_view(), name="single_category"),
    
    # Update a category
    path('categories/update/<int:pk>/', CategoryUpdateView.as_view(), name="update_category"),
    
    # Delete a category
    path('categories/delete/<int:pk>/', CategoryDeleteView.as_view(), name="delete_category"),
    
    # ---------------- PRODUCT ----------------
    # List all products / Add new product
    path('products/', ProductCreateListView.as_view(), name="list_and_product"),
    
    # Retrieve / Update / Delete single product safely
    path('products/<int:pk>/', ProductRetriveUpdateDeleteView.as_view(), name="product_retrieve_update_delete"),
    
    # Optional: separate endpoint for deleting product (if you want)
    # path('products/delete/<int:pk>/', ProductDeleteView.as_view(), name="delete_product"),
]
