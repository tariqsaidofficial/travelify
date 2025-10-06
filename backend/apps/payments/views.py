"""
Payments Views - Complete payment processing API
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Q
from decimal import Decimal
from datetime import datetime, timedelta
from django.utils import timezone

from core.permissions import IsOwnerOrReadOnly, IsAdminOrOwner
from core.utils.pagination import StandardResultsSetPagination
from core.utils.responses import success_response, error_response

from .models import (
    PaymentMethod, Transaction, Refund, UserPaymentMethod,
    Currency, ExchangeRate, CurrencyConversion
)
from .serializers import (
    PaymentMethodSerializer, TransactionSerializer, TransactionCreateSerializer,
    RefundSerializer, RefundCreateSerializer, UserPaymentMethodSerializer,
    CurrencySerializer, ExchangeRateSerializer, CurrencyConversionSerializer,
    PaymentAnalyticsSerializer, CurrencyConvertSerializer, PaymentConfigSerializer
)
from .services import PaymentService, CurrencyService, UserPaymentMethodService

class PaymentMethodViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing payment methods
    """
    queryset = PaymentMethod.objects.all()
    serializer_class = PaymentMethodSerializer
    permission_classes = [IsAdminOrOwner]
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by active status
        is_active = self.request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        # Filter by type
        payment_type = self.request.query_params.get('type')
        if payment_type:
            queryset = queryset.filter(type=payment_type)
        
        return queryset.order_by('name')
    
    @action(detail=True, methods=['post'])
    def calculate_fee(self, request, pk=None):
        """Calculate processing fee for given amount"""
        payment_method = self.get_object()
        amount = request.data.get('amount')
        
        if not amount:
            return error_response("Amount is required", status.HTTP_400_BAD_REQUEST)
        
        try:
            amount = Decimal(str(amount))
            fee = payment_method.calculate_fee(amount)
            return success_response({
                'amount': amount,
                'fee': fee,
                'net_amount': amount - fee
            })
        except (ValueError, TypeError):
            return error_response("Invalid amount", status.HTTP_400_BAD_REQUEST)


class TransactionViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing transactions
    """
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Users can only see their own transactions unless they're admin
        if not self.request.user.is_staff:
            queryset = queryset.filter(user=self.request.user)
        
        # Filter by status
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Filter by payment method
        payment_method = self.request.query_params.get('payment_method')
        if payment_method:
            queryset = queryset.filter(payment_method=payment_method)
        
        # Filter by date range
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        
        if start_date:
            try:
                start_date = datetime.fromisoformat(start_date)
                queryset = queryset.filter(created_at__gte=start_date)
            except ValueError:
                pass
        
        if end_date:
            try:
                end_date = datetime.fromisoformat(end_date)
                queryset = queryset.filter(created_at__lte=end_date)
            except ValueError:
                pass
        
        return queryset.order_by('-created_at')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return TransactionCreateSerializer
        return TransactionSerializer
    
    @action(detail=True, methods=['post'])
    def refund(self, request, pk=None):
        """Create a refund for this transaction"""
        transaction = self.get_object()
        
        # Check permissions
        if not request.user.is_staff and transaction.user != request.user:
            return error_response("Permission denied", status.HTTP_403_FORBIDDEN)
        
        amount = request.data.get('amount')
        reason = request.data.get('reason', 'Customer request')
        
        try:
            refund = PaymentService.create_refund(
                transaction=transaction,
                amount=Decimal(str(amount)) if amount else None,
                reason=reason,
                processed_by=request.user
            )
            
            serializer = RefundSerializer(refund)
            return success_response(serializer.data, status.HTTP_201_CREATED)
            
        except Exception as e:
            return error_response(str(e), status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def analytics(self, request):
        """Get transaction analytics"""
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        try:
            if start_date:
                start_date = datetime.fromisoformat(start_date)
            if end_date:
                end_date = datetime.fromisoformat(end_date)
        except ValueError:
            return error_response("Invalid date format", status.HTTP_400_BAD_REQUEST)
        
        user = None if request.user.is_staff else request.user
        analytics = PaymentService.get_payment_analytics(user, start_date, end_date)
        
        return success_response(analytics)


class RefundViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing refunds
    """
    queryset = Refund.objects.all()
    serializer_class = RefundSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Users can only see refunds for their own transactions unless they're admin
        if not self.request.user.is_staff:
            queryset = queryset.filter(transaction__user=self.request.user)
        
        # Filter by status
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Filter by transaction
        transaction_id = self.request.query_params.get('transaction')
        if transaction_id:
            queryset = queryset.filter(transaction=transaction_id)
        
        return queryset.order_by('-created_at')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return RefundCreateSerializer
        return RefundSerializer
    
    def perform_create(self, serializer):
        serializer.save(processed_by=self.request.user)


class UserPaymentMethodViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing user payment methods
    """
    queryset = UserPaymentMethod.objects.all()
    serializer_class = UserPaymentMethodSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        return super().get_queryset().filter(
            user=self.request.user,
            is_active=True
        ).order_by('-is_default', '-created_at')
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    @action(detail=True, methods=['post'])
    def set_default(self, request, pk=None):
        """Set this payment method as default"""
        try:
            payment_method = UserPaymentMethodService.set_default_payment_method(
                request.user, pk
            )
            serializer = self.get_serializer(payment_method)
            return success_response(serializer.data)
        except Exception as e:
            return error_response(str(e), status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['delete'])
    def remove(self, request, pk=None):
        """Remove this payment method"""
        try:
            UserPaymentMethodService.remove_payment_method(request.user, pk)
            return success_response({"message": "Payment method removed successfully"})
        except Exception as e:
            return error_response(str(e), status.HTTP_400_BAD_REQUEST)


class CurrencyViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing currencies
    """
    queryset = Currency.objects.all()
    serializer_class = CurrencySerializer
    permission_classes = [IsAdminOrOwner]
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by active status
        is_active = self.request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        return queryset.order_by('sort_order', 'code')
    
    @action(detail=False, methods=['get'])
    def supported(self, request):
        """Get list of supported currencies"""
        currencies = CurrencyService.get_supported_currencies()
        serializer = self.get_serializer(currencies, many=True)
        return success_response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def base(self, request):
        """Get base currency"""
        base_currency = CurrencyService.get_base_currency()
        if base_currency:
            serializer = self.get_serializer(base_currency)
            return success_response(serializer.data)
        return error_response("Base currency not configured", status.HTTP_404_NOT_FOUND)


# API Views for Payment Processing
class ProcessPaymentView(APIView):
    """
    Process a payment transaction
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """Process payment"""
        try:
            # Get payment data
            payment_method_id = request.data.get('payment_method')
            amount = request.data.get('amount')
            currency = request.data.get('currency', 'USD')
            description = request.data.get('description', '')
            metadata = request.data.get('metadata', {})
            
            # Validate required fields
            if not payment_method_id or not amount:
                return error_response(
                    "Payment method and amount are required", 
                    status.HTTP_400_BAD_REQUEST
                )
            
            # Get payment method
            payment_method = get_object_or_404(PaymentMethod, id=payment_method_id)
            
            # Process payment
            transaction = PaymentService.process_payment(
                user=request.user,
                payment_method=payment_method,
                amount=Decimal(str(amount)),
                currency=currency,
                description=description,
                metadata=metadata
            )
            
            serializer = TransactionSerializer(transaction)
            return success_response(serializer.data, status.HTTP_201_CREATED)
            
        except Exception as e:
            return error_response(str(e), status.HTTP_400_BAD_REQUEST)


class CurrencyConvertView(APIView):
    """
    Convert currency amounts
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """Convert currency"""
        serializer = CurrencyConvertSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                from_currency = serializer.validated_data['from_currency']
                to_currency = serializer.validated_data['to_currency']
                amount = serializer.validated_data['amount']
                
                converted_amount = CurrencyService.convert_currency(
                    from_currency, to_currency, amount
                )
                
                return success_response({
                    'from_currency': from_currency,
                    'to_currency': to_currency,
                    'original_amount': amount,
                    'converted_amount': converted_amount
                })
                
            except Exception as e:
                return error_response(str(e), status.HTTP_400_BAD_REQUEST)
        
        return error_response(serializer.errors, status.HTTP_400_BAD_REQUEST)


class PaymentConfigView(APIView):
    """
    Get payment configuration
    """
    def get(self, request):
        """Get payment configuration"""
        try:
            supported_currencies = CurrencyService.get_supported_currencies()
            active_payment_methods = PaymentMethod.objects.filter(is_active=True)
            base_currency = CurrencyService.get_base_currency()
            
            config_data = {
                'supported_currencies': CurrencySerializer(supported_currencies, many=True).data,
                'active_payment_methods': PaymentMethodSerializer(active_payment_methods, many=True).data,
                'base_currency': CurrencySerializer(base_currency).data if base_currency else None,
                'conversion_fee_percentage': 2.5,  # Default conversion fee
                'minimum_amounts': {
                    'USD': '1.00',
                    'EUR': '1.00',
                    'SAR': '5.00'
                },
                'maximum_amounts': {
                    'USD': '10000.00',
                    'EUR': '10000.00',
                    'SAR': '50000.00'
                }
            }
            
            return success_response(config_data)
            
        except Exception as e:
            return error_response(str(e), status.HTTP_500_INTERNAL_SERVER_ERROR)


class ExchangeRateViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing exchange rates
    """
    queryset = ExchangeRate.objects.all()
    serializer_class = ExchangeRateSerializer
    permission_classes = [IsAdminOrOwner]
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by active status
        is_active = self.request.query_params.get('is_active')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        # Filter by currency pair
        from_currency = self.request.query_params.get('from_currency')
        to_currency = self.request.query_params.get('to_currency')
        
        if from_currency:
            queryset = queryset.filter(from_currency__code=from_currency)
        
        if to_currency:
            queryset = queryset.filter(to_currency__code=to_currency)
        
        return queryset.order_by('-effective_date')
    
    @action(detail=False, methods=['get'])
    def current(self, request):
        """Get current exchange rates"""
        from_currency = request.query_params.get('from_currency')
        to_currency = request.query_params.get('to_currency')
        
        queryset = self.get_queryset().filter(is_active=True)
        
        if from_currency and to_currency:
            queryset = queryset.filter(
                from_currency__code=from_currency,
                to_currency__code=to_currency
            )
        
        # Get the most recent rates
        rates = queryset[:10]  # Limit to 10 most recent
        serializer = self.get_serializer(rates, many=True)
        return success_response(serializer.data)


class CurrencyConversionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing currency conversions (read-only)
    """
    queryset = CurrencyConversion.objects.all()
    serializer_class = CurrencyConversionSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Users can only see their own conversions unless they're admin
        if not self.request.user.is_staff:
            queryset = queryset.filter(user=self.request.user)
        
        # Filter by currency
        from_currency = self.request.query_params.get('from_currency')
        to_currency = self.request.query_params.get('to_currency')
        
        if from_currency:
            queryset = queryset.filter(from_currency__code=from_currency)
        
        if to_currency:
            queryset = queryset.filter(to_currency__code=to_currency)
        
        return queryset.order_by('-created_at')