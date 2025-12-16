from rest_framework import generics
from .models import *
from .serializers import *
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .filter import ProductFilter
from rest_framework.permissions import IsAuthenticated, IsAdminUser , AllowAny

# Create your views here.

# getting all category
class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [AllowAny]
    
# adding new category
class CategoryCreateView(generics.CreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [IsAdminUser] #only admin can add new category
    
    
# getting single category
class CategoryRetrieveView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [AllowAny]
    

# update category
class CategoryUpdateView(generics.UpdateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [IsAdminUser]
    
# delete category
class CategoryDeleteView(generics.DestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [IsAdminUser]
    
    
# getting and adding new products
class ProductCreateListView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    
    filter_backends = [DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    filterset_fields = ['category']  # http://127.0.0.1:8000/api/products/?category=category_id
    
    filterset_class = ProductFilter #coustom filter 
    
    search_fields = ['name', 'description'] # http://127.0.0.1:8000/api/products/?search=product_name or discription name
    
    ordering_fields = ['created_at', 'price']# http://127.0.0.1:8000/api/products/?odering=-created_at or created_at or -price or price
    
# retrive, update and delete product
class ProductRetriveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers