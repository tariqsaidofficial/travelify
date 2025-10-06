"""
Payment Services - Unified payment processing service
"""
import logging
from decimal import Decimal
from typing import Dict, Optional, Any, Union
from datetime import datetime, timedelta
from django.core.exceptions import ValidationError
from django.db import transaction as db_transaction
from django.utils import timezone
from django.contrib.auth import get_user_model
from django.db.models import Sum, Count, Q, Avg
from ..models import (
    PaymentMethod, Transaction, Refund, UserPaymentMethod,
    Currency, ExchangeRate, CurrencyConversion
)

User = get_user_model()
logger = logging.getLogger(__name__)


class PaymentService:
    """
    Unified payment service for processing payments and refunds
    """
    
    @staticmethod
    def process_payment(user, payment_method, amount, currency='USD', 
                       content_object=None, description='', metadata=None):
        """
        Process a payment transaction
        """
        with db_transaction.atomic():
            # Calculate processing fee
            processing_fee = payment_method.calculate_fee(amount)
            
            # Create transaction
            transaction = Transaction.objects.create(
                user=user,
                payment_method=payment_method,
                gateway=Transaction.Gateway.INTERNAL,
                amount=amount,
                currency=currency,
                processing_fee=processing_fee,
                description=description,
                metadata=metadata or {},
                content_object=content_object
            )
            
            # Simulate payment processing
            transaction.status = Transaction.Status.COMPLETED
            transaction.processed_at = timezone.now()
            transaction.save()
            
            return transaction
    
    @staticmethod
    def create_refund(transaction, amount=None, reason='Customer request', processed_by=None):
        """
        Create a refund for a transaction
        """
        if not transaction.can_refund():
            raise ValidationError("Transaction cannot be refunded")
        
        refund_amount = amount or transaction.get_refundable_amount()
        
        if refund_amount <= 0:
            raise ValidationError("Invalid refund amount")
        
        with db_transaction.atomic():
            refund = Refund.objects.create(
                transaction=transaction,
                amount=refund_amount,
                reason=reason,
                processed_by=processed_by,
                type=Refund.Type.FULL if refund_amount == transaction.amount else Refund.Type.PARTIAL
            )
            
            # Update refund status
            refund.status = Refund.Status.COMPLETED
            refund.processed_at = timezone.now()
            refund.save()
            
            # Update transaction status
            if refund_amount == transaction.amount:
                transaction.status = Transaction.Status.REFUNDED
            else:
                transaction.status = Transaction.Status.PARTIALLY_REFUNDED
            transaction.save()
            
            return refund
    
    @staticmethod
    def get_payment_analytics(user=None, start_date=None, end_date=None):
        """
        Get payment analytics data
        """
        queryset = Transaction.objects.all()
        
        if user:
            queryset = queryset.filter(user=user)
        
        if start_date:
            queryset = queryset.filter(created_at__gte=start_date)
        
        if end_date:
            queryset = queryset.filter(created_at__lte=end_date)
        
        total_transactions = queryset.count()
        successful_transactions = queryset.filter(status=Transaction.Status.COMPLETED).count()
        failed_transactions = queryset.filter(status=Transaction.Status.FAILED).count()
        
        total_amount = queryset.filter(
            status=Transaction.Status.COMPLETED
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')
        
        total_fees = queryset.filter(
            status=Transaction.Status.COMPLETED
        ).aggregate(total=Sum('processing_fee'))['total'] or Decimal('0.00')
        
        total_refunds = Refund.objects.filter(
            transaction__in=queryset,
            status=Refund.Status.COMPLETED
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')
        
        success_rate = (successful_transactions / total_transactions * 100) if total_transactions > 0 else 0
        
        avg_amount = queryset.filter(
            status=Transaction.Status.COMPLETED
        ).aggregate(avg=Avg('amount'))['avg'] or Decimal('0.00')
        
        return {
            'total_transactions': total_transactions,
            'successful_transactions': successful_transactions,
            'failed_transactions': failed_transactions,
            'success_rate': round(success_rate, 2),
            'total_amount': total_amount,
            'average_transaction_amount': avg_amount,
            'total_fees': total_fees,
            'total_refunds': total_refunds
        }


class CurrencyService:
    """
    Service for currency conversion and management
    """
    
    @staticmethod
    def convert_currency(from_currency_code, to_currency_code, amount):
        """
        Convert amount from one currency to another
        """
        if from_currency_code == to_currency_code:
            return amount
        
        try:
            from_currency = Currency.objects.get(code=from_currency_code, is_active=True)
            to_currency = Currency.objects.get(code=to_currency_code, is_active=True)
            
            # Get exchange rate
            exchange_rate = ExchangeRate.objects.filter(
                from_currency=from_currency,
                to_currency=to_currency,
                is_active=True
            ).first()
            
            if not exchange_rate:
                raise ValidationError(f"Exchange rate not found for {from_currency_code} to {to_currency_code}")
            
            if exchange_rate.is_expired():
                raise ValidationError("Exchange rate has expired")
            
            converted_amount = exchange_rate.convert_amount(amount)
            
            # Create conversion record
            CurrencyConversion.objects.create(
                from_currency=from_currency,
                to_currency=to_currency,
                from_amount=amount,
                to_amount=converted_amount,
                exchange_rate=exchange_rate.rate
            )
            
            return converted_amount
            
        except Currency.DoesNotExist:
            raise ValidationError("Invalid currency code")
    
    @staticmethod
    def get_supported_currencies():
        """
        Get list of supported currencies
        """
        return Currency.objects.filter(is_active=True).order_by('sort_order', 'code')
    
    @staticmethod
    def get_base_currency():
        """
        Get the base currency
        """
        return Currency.objects.filter(is_base_currency=True).first()


class UserPaymentMethodService:
    """
    Service for managing user payment methods
    """
    
    @staticmethod
    def add_payment_method(user, payment_method, display_name, external_id=None, 
                          last_four_digits=None, expires_at=None, is_default=False):
        """
        Add a payment method for a user
        """
        user_payment_method = UserPaymentMethod.objects.create(
            user=user,
            payment_method=payment_method,
            display_name=display_name,
            external_id=external_id or '',
            last_four_digits=last_four_digits or '',
            expires_at=expires_at,
            is_default=is_default
        )
        
        return user_payment_method
    
    @staticmethod
    def set_default_payment_method(user, payment_method_id):
        """
        Set a payment method as default for a user
        """
        try:
            payment_method = UserPaymentMethod.objects.get(
                id=payment_method_id,
                user=user,
                is_active=True
            )
            
            # Remove default from other methods
            UserPaymentMethod.objects.filter(
                user=user,
                is_default=True
            ).update(is_default=False)
            
            # Set as default
            payment_method.is_default = True
            payment_method.save()
            
            return payment_method
            
        except UserPaymentMethod.DoesNotExist:
            raise ValidationError("Payment method not found")
    
    @staticmethod
    def remove_payment_method(user, payment_method_id):
        """
        Remove a payment method for a user
        """
        try:
            payment_method = UserPaymentMethod.objects.get(
                id=payment_method_id,
                user=user
            )
            
            payment_method.is_active = False
            payment_method.save()
            
            # If this was the default, set another as default
            if payment_method.is_default:
                other_method = UserPaymentMethod.objects.filter(
                    user=user,
                    is_active=True
                ).first()
                
                if other_method:
                    other_method.is_default = True
                    other_method.save()
            
            return True
            
        except UserPaymentMethod.DoesNotExist:
            raise ValidationError("Payment method not found")
