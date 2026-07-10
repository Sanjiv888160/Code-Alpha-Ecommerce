from django.urls import path
from .views import category_list, product_list, ProductDetailAPIView

urlpatterns = [
    path("categories/", category_list, name="category-list"),

    path("products/", product_list, name="product-list"),

    path("products/<int:pk>/", ProductDetailAPIView.as_view(), name="product-detail"),
]