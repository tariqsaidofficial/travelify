"""
Payments URL Configuration
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for ViewSets
router = DefaultRouter()
router.register(r'methods', views.PaymentMethodViewSet, basename='paymentmethod')
router.register(r'transactions', views.TransactionViewSet, basename='transaction')
router.register(r'refunds', views.RefundViewSet, basename='refund')
router.register(r'user-methods', views.UserPaymentMethodViewSet, basename='userpaymentmethod')
router.register(r'currencies', views.CurrencyViewSet, basename='currency')
router.register(r'exchange-rates', views.ExchangeRateViewSet, basename='exchangerate')
router.register(r'conversions', views.CurrencyConversionViewSet, basename='currencyconversion')

urlpatterns = [
    # ViewSet URLs
    path('', include(router.urls)),
    
    # Payment Processing
    path('process/', views.ProcessPaymentView.as_view(), name='process-payment'),
    
    # Currency Conversion
    path('convert/', views.CurrencyConvertView.as_view(), name='currency-convert'),
    
    # Payment Configuration
    path('config/', views.PaymentConfigView.as_view(), name='payment-config'),
]