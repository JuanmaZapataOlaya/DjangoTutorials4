from django.urls import path
from .views import HomePageView, AboutPageView, ContactView
from .views import ProductIndexView, ProductShowView, ProductCreateView
from .views import CartView, CartRemoveAllView
from .views import ImageViewFactory, ProductListAPIView
from .utils import ImageLocalStorage


urlpatterns = [
    path("", HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('products/', ProductIndexView.as_view(), name='products'), 
    path('products/create', ProductCreateView.as_view(), name='form'), 
    path('products/<str:id>', ProductShowView.as_view(), name='show'),
    path('cart/', CartView.as_view(), name='cart_index'), 
    path('cart/add/<str:product_id>', CartView.as_view(), name='cart_add'), 
    path('cart/removeAll', CartRemoveAllView.as_view(), name='cart_removeAll'),
    path('image/', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_index'), 
    path('image/save', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_save'),
    path('api/products/', ProductListAPIView.as_view(), name='api-products'),
]