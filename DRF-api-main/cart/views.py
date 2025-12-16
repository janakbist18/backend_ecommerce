from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import CartItemSerializer, CartSerializer
from .models import Cart, CartItem

# --------------------------
# Cart View
# --------------------------
class CartView(generics.RetrieveAPIView):
    """
    Get the authenticated user's cart along with all cart items.
    """
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        # Get or create a cart for the current user
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        return cart


# --------------------------
# Cart Item Create View
# --------------------------
class CartItemCreateView(generics.CreateAPIView):
    """
    Add a product to the authenticated user's cart.
    If the product already exists in the cart, increase its quantity.
    """
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer_context(self):
        
        context = super().get_serializer_context()
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        context['cart'] = cart
        return context

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cart_item = serializer.save()
        return Response({
            "success": True,
            "message": "Product added to cart successfully",
            "cart_item": CartItemSerializer(cart_item).data
        }, status=status.HTTP_201_CREATED)

# remove cart item
class CartItemRemoveView(generics.DestroyAPIView):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]