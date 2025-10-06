"""
Commerce URL Configuration
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for ViewSets
router = DefaultRouter()
router.register(r'categories', views.ProductCategoryViewSet, basename='productcategory')
router.register(r'products', views.DigitalProductViewSet, basename='digitalproduct')
router.register(r'orders', views.OrderViewSet, basename='order')
router.register(r'reviews', views.ProductReviewViewSet, basename='productreview')

urlpatterns = [
    # ViewSet URLs
    path('', include(router.urls)),
    
    # Product Management
    path('products/featured/', views.FeaturedProductsView.as_view(), name='featured-products'),
    path('products/search/', views.ProductSearchView.as_view(), name='product-search'),
    path('products/recommendations/', views.ProductRecommendationsView.as_view(), name='product-recommendations'),
    path('products/<uuid:product_id>/download/', views.ProductDownloadView.as_view(), name='product-download'),
    path('products/<uuid:product_id>/preview/', views.ProductPreviewView.as_view(), name='product-preview'),
    
    # Category Management
    path('categories/tree/', views.CategoryTreeView.as_view(), name='category-tree'),
    path('categories/<uuid:category_id>/products/', views.CategoryProductsView.as_view(), name='category-products'),
    
    # Order Management
    path('orders/create/', views.CreateOrderView.as_view(), name='create-order'),
    path('orders/<uuid:order_id>/confirm/', views.ConfirmOrderView.as_view(), name='confirm-order'),
    path('orders/<uuid:order_id>/cancel/', views.CancelOrderView.as_view(), name='cancel-order'),
    path('orders/<uuid:order_id>/items/', views.OrderItemsView.as_view(), name='order-items'),
    path('orders/history/', views.OrderHistoryView.as_view(), name='order-history'),
    
    # Shopping Cart
    path('cart/', views.ShoppingCartView.as_view(), name='shopping-cart'),
    path('cart/add/', views.AddToCartView.as_view(), name='add-to-cart'),
    path('cart/remove/', views.RemoveFromCartView.as_view(), name='remove-from-cart'),
    path('cart/clear/', views.ClearCartView.as_view(), name='clear-cart'),
    path('cart/checkout/', views.CheckoutView.as_view(), name='checkout'),
    
    # Reviews and Ratings
    path('reviews/product/<uuid:product_id>/', views.ProductReviewsView.as_view(), name='product-reviews'),
    path('reviews/user/', views.UserReviewsView.as_view(), name='user-reviews'),
    path('reviews/<uuid:review_id>/helpful/', views.MarkReviewHelpfulView.as_view(), name='mark-review-helpful'),
    
    # Wishlist
    path('wishlist/', views.WishlistView.as_view(), name='wishlist'),
    path('wishlist/add/', views.AddToWishlistView.as_view(), name='add-to-wishlist'),
    path('wishlist/remove/', views.RemoveFromWishlistView.as_view(), name='remove-from-wishlist'),
    
    # Analytics and Reports
    path('analytics/sales/', views.SalesAnalyticsView.as_view(), name='sales-analytics'),
    path('analytics/products/', views.ProductAnalyticsView.as_view(), name='product-analytics'),
    path('analytics/customers/', views.CustomerAnalyticsView.as_view(), name='customer-analytics'),
    
    # Seller Dashboard
    path('seller/dashboard/', views.SellerDashboardView.as_view(), name='seller-dashboard'),
    path('seller/products/', views.SellerProductsView.as_view(), name='seller-products'),
    path('seller/orders/', views.SellerOrdersView.as_view(), name='seller-orders'),
    path('seller/analytics/', views.SellerAnalyticsView.as_view(), name='seller-analytics'),
    
    # Inventory Management
    path('inventory/', views.InventoryView.as_view(), name='inventory'),
    path('inventory/low-stock/', views.LowStockView.as_view(), name='low-stock'),
    path('inventory/update/', views.UpdateInventoryView.as_view(), name='update-inventory'),
    
    # Discounts and Coupons
    path('discounts/', views.DiscountListView.as_view(), name='discounts'),
    path('discounts/apply/', views.ApplyDiscountView.as_view(), name='apply-discount'),
    path('coupons/validate/', views.ValidateCouponView.as_view(), name='validate-coupon'),
]