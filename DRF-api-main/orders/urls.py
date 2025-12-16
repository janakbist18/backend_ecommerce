from django.urls import path
from .views import OrderView, EsewaSuccessAPIView

urlpatterns=[
    # http://localhost:5173/api/orders/
    path('orders/',OrderView.as_view(),name="order-create-list"),
    
    
    path('orders/esewa/verify/', EsewaSuccessAPIView.as_view(), name="esewa-verify")
    
    
    
]