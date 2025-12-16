from django.urls import path
from .views import CartView,CartItemCreateView,CartItemRemoveView

urlpatterns = [
    # gat -> http://127.0.0.1:8000/api/cart/list/
    path('list/', CartView.as_view(), name="cart-list-create"),
    
    # post-> http://127.0.0.1:8000/api/cart/create/
    path('create/',CartItemCreateView.as_view(), name="create-cart"),

    # delete cart ->http://127.0.0.1:8000/api/cart/delete/1/
    path('delete/<int:pk>/',CartItemRemoveView.as_view(), name="cart-remove")
]
