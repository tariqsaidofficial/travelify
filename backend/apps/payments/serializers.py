"""
Payments Serializers - API serialization for payment models
"""
from rest_framework import serializers
from decimal import Decimal
from django.db import models
from django.utils.translation import gettext_lazy as _
from .models import (
    PaymentMethod, Transaction, Refund, UserPaymentMethod,
    Currency, ExchangeRate, CurrencyConversion
)


class CurrencySerializer(serializers.ModelSerializer):
    """Serializer for Currency model"""
    
    class Meta:
        model = Currency
        fields = [
            'id', 'code', 'name', 'symbol', 'decimal_places',
            'is_active', 'is_base_currency', 'sort_order',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_code(self, value):
        """Validate currency code format"""
        if len(value) != 3:
            raise serializers.ValidationError(_("Currency code must be exactly 3 characters"))
        return value.upper()


class ExchangeRateSerializer(serializers.ModelSerializer):
    """Serializer for ExchangeRate model"""
    from_currency_code = serializers.CharField(source='from_currency.code', read_only=True)
    to_currency_code = serializers.CharField(source='to_currency.code', read_only=True)
    is_expired = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = ExchangeRate
        fields = [
            'id', 'from_currency', 'to_currency', 'from_currency_code', 'to_currency_code',
            'rate', 'source', 'effective_date', 'expires_at', 'is_active', 'is_expired',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'effective_date', 'created_at', 'updated_at']
    
    def validate(self, data):
        """Validate exchange rate data"""
        if data['from_currency'] == data['to_currency']:
            raise serializers.ValidationError(_("From and to currencies cannot be the same"))
        
        if data['rate'] <= 0:
            raise serializers.ValidationError(_("Exchange rate must be positive"))
        
        return data


class CurrencyConversionSerializer(serializers.ModelSerializer):
    """Serializer for CurrencyConversion model"""
    from_currency_code = serializers.CharField(source='from_currency.code', read_only=True)
    to_currency_code = serializers.CharField(source='to_currency.code', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = CurrencyConversion
        fields = [
            'id', 'from_currency', 'to_currency', 'from_currency_code', 'to_currency_code',
            'from_amount', 'to_amount', 'exchange_rate', 'conversion_fee',
            'reference_type', 'reference_id', 'user', 'user_email',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class PaymentMethodSerializer(serializers.ModelSerializer):
    """Serializer for PaymentMethod model"""
    
    class Meta:
        model = PaymentMethod
        fields = [
            'id', 'name', 'type', 'is_active', 'icon', 'description',
            'fixed_fee', 'percentage_fee', 'min_amount', 'max_amount',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_percentage_fee(self, value):
        """Validate percentage fee is reasonable"""
        if value < 0 or value > 100:
            raise serializers.ValidationError(_("Percentage fee must be between 0 and 100"))
        return value


class TransactionSerializer(serializers.ModelSerializer):
    """Serializer for Transaction model"""
    user_email = serializers.CharField(source='user.email', read_only=True)
    payment_method_name = serializers.CharField(source='payment_method.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    type_display = serializers.CharField(source='get_type_display', read_only=True)
    gateway_display = serializers.CharField(source='get_gateway_display', read_only=True)
    
    class Meta:
        model = Transaction
        fields = [
            'id', 'user', 'user_email', 'content_type', 'object_id',
            'transaction_id', 'external_transaction_id', 'type', 'type_display',
            'status', 'status_display', 'payment_method', 'payment_method_name',
            'gateway', 'gateway_display', 'amount', 'currency', 'processing_fee',
            'net_amount', 'description', 'failure_reason', 'gateway_response',
            'metadata', 'created_at', 'updated_at', 'processed_at'
        ]
        read_only_fields = [
            'id', 'transaction_id', 'net_amount', 'created_at', 'updated_at', 'processed_at'
        ]
    
    def validate_amount(self, value):
        """Validate transaction amount"""
        if value <= 0:
            raise serializers.ValidationError(_("Amount must be positive"))
        return value


class TransactionCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating transactions"""
    
    class Meta:
        model = Transaction
        fields = [
            'user', 'content_type', 'object_id', 'type', 'payment_method',
            'gateway', 'amount', 'currency', 'description', 'metadata'
        ]
    
    def create(self, validated_data):
        """Create transaction with auto-generated transaction_id"""
        import uuid
        validated_data['transaction_id'] = f"TXN_{uuid.uuid4().hex[:12].upper()}"
        
        # Calculate processing fee
        payment_method = validated_data['payment_method']
        amount = validated_data['amount']
        processing_fee = payment_method.calculate_fee(amount)
        validated_data['processing_fee'] = processing_fee
        validated_data['net_amount'] = amount - processing_fee
        
        return super().create(validated_data)


class RefundSerializer(serializers.ModelSerializer):
    """Serializer for Refund model"""
    transaction_id = serializers.CharField(source='transaction.transaction_id', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    type_display = serializers.CharField(source='get_type_display', read_only=True)
    processed_by_email = serializers.CharField(source='processed_by.email', read_only=True)
    
    class Meta:
        model = Refund
        fields = [
            'id', 'transaction', 'transaction_id', 'refund_id', 'external_refund_id',
            'type', 'type_display', 'status', 'status_display', 'amount', 'reason',
            'notes', 'processed_by', 'processed_by_email', 'failure_reason',
            'gateway_response', 'created_at', 'updated_at', 'processed_at'
        ]
        read_only_fields = [
            'id', 'refund_id', 'processed_at', 'created_at', 'updated_at'
        ]
    
    def validate_amount(self, value):
        """Validate refund amount"""
        if value <= 0:
            raise serializers.ValidationError(_("Refund amount must be positive"))
        return value
    
    def validate(self, data):
        """Validate refund against transaction"""
        transaction = data.get('transaction')
        amount = data.get('amount')
        
        if transaction and amount:
            if amount > transaction.amount:
                raise serializers.ValidationError(_("Refund amount cannot exceed transaction amount"))
            
            # Check if transaction has enough remaining amount for refund
            total_refunded = transaction.refunds.filter(
                status__in=['COMPLETED', 'PROCESSING']
            ).aggregate(
                total=models.Sum('amount')
            )['total'] or Decimal('0.00')
            
            if (total_refunded + amount) > transaction.amount:
                raise serializers.ValidationError(_("Total refunds cannot exceed transaction amount"))
        
        return data


class RefundCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating refunds"""
    
    class Meta:
        model = Refund
        fields = ['transaction', 'type', 'amount', 'reason', 'notes']
    
    def create(self, validated_data):
        """Create refund with auto-generated refund_id"""
        import uuid
        validated_data['refund_id'] = f"REF_{uuid.uuid4().hex[:12].upper()}"
        return super().create(validated_data)


class UserPaymentMethodSerializer(serializers.ModelSerializer):
    """Serializer for UserPaymentMethod model"""
    payment_method_name = serializers.CharField(source='payment_method.name', read_only=True)
    payment_method_type = serializers.CharField(source='payment_method.type', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    is_expired = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = UserPaymentMethod
        fields = [
            'id', 'user', 'user_email', 'payment_method', 'payment_method_name',
            'payment_method_type', 'external_id', 'display_name', 'last_four_digits',
            'expires_at', 'is_expired', 'is_default', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate(self, data):
        """Validate user payment method"""
        user = data.get('user')
        is_default = data.get('is_default', False)
        
        # If this is being set as default, ensure user doesn't have another default
        if is_default and user:
            existing_default = UserPaymentMethod.objects.filter(
                user=user, is_default=True
            ).exclude(id=self.instance.id if self.instance else None).exists()
            
            if existing_default:
                # This will be handled in the model's save method
                pass
        
        return data


class PaymentAnalyticsSerializer(serializers.Serializer):
    """Serializer for payment analytics data"""
    total_transactions = serializers.IntegerField()
    total_amount = serializers.DecimalField(max_digits=20, decimal_places=2)
    successful_transactions = serializers.IntegerField()
    failed_transactions = serializers.IntegerField()
    success_rate = serializers.FloatField()
    average_transaction_amount = serializers.DecimalField(max_digits=20, decimal_places=2)
    total_fees = serializers.DecimalField(max_digits=20, decimal_places=2)
    total_refunds = serializers.DecimalField(max_digits=20, decimal_places=2)
    currency_breakdown = serializers.DictField()
    payment_method_breakdown = serializers.DictField()
    daily_stats = serializers.ListField()


class CurrencyConvertSerializer(serializers.Serializer):
    """Serializer for currency conversion requests"""
    from_currency = serializers.CharField(max_length=3)
    to_currency = serializers.CharField(max_length=3)
    amount = serializers.DecimalField(max_digits=20, decimal_places=8)
    
    def validate_from_currency(self, value):
        """Validate from currency exists and is active"""
        try:
            currency = Currency.objects.get(code=value.upper(), is_active=True)
            return currency.code
        except Currency.DoesNotExist:
            raise serializers.ValidationError(_("Invalid or inactive from currency"))
    
    def validate_to_currency(self, value):
        """Validate to currency exists and is active"""
        try:
            currency = Currency.objects.get(code=value.upper(), is_active=True)
            return currency.code
        except Currency.DoesNotExist:
            raise serializers.ValidationError(_("Invalid or inactive to currency"))
    
    def validate_amount(self, value):
        """Validate amount is positive"""
        if value <= 0:
            raise serializers.ValidationError(_("Amount must be positive"))
        return value


class PaymentConfigSerializer(serializers.Serializer):
    """Serializer for payment configuration"""
    supported_currencies = CurrencySerializer(many=True, read_only=True)
    active_payment_methods = PaymentMethodSerializer(many=True, read_only=True)
    base_currency = CurrencySerializer(read_only=True)
    conversion_fee_percentage = serializers.FloatField()
    minimum_amounts = serializers.DictField()
    maximum_amounts = serializers.DictField()