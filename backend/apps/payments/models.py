"""
Payments Models - Payment processing and transaction management
"""
import uuid
from decimal import Decimal
from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _

# Currency models will be added at the end of this file
from django.contrib.auth import get_user_model

User = get_user_model()


class PaymentMethod(models.Model):
    """
    Available payment methods
    """
    class Type(models.TextChoices):
        CREDIT_CARD = 'CREDIT_CARD', _('Credit Card')
        DEBIT_CARD = 'DEBIT_CARD', _('Debit Card')
        PAYPAL = 'PAYPAL', _('PayPal')
        APPLE_PAY = 'APPLE_PAY', _('Apple Pay')
        GOOGLE_PAY = 'GOOGLE_PAY', _('Google Pay')
        BANK_TRANSFER = 'BANK_TRANSFER', _('Bank Transfer')
        LOYALTY_POINTS = 'LOYALTY_POINTS', _('Loyalty Points')
        WALLET = 'WALLET', _('Digital Wallet')
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Method information
    name = models.CharField(max_length=100)
    type = models.CharField(
        max_length=20,
        choices=Type.choices,
        help_text=_("Payment method type")
    )
    
    # Configuration
    is_active = models.BooleanField(default=True)
    icon = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    
    # Processing fees
    fixed_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Fixed fee per transaction")
    )
    
    percentage_fee = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.00,
        help_text=_("Percentage fee per transaction")
    )
    
    # Limits
    min_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Minimum transaction amount")
    )
    
    max_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text=_("Maximum transaction amount")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'payment_methods'
        verbose_name = _('Payment Method')
        verbose_name_plural = _('Payment Methods')
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def calculate_fee(self, amount):
        """Calculate processing fee for given amount"""
        fee = self.fixed_fee + (amount * self.percentage_fee / 100)
        return fee


class Transaction(models.Model):
    """
    Payment transactions for bookings and orders
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', _('Pending')
        PROCESSING = 'PROCESSING', _('Processing')
        COMPLETED = 'COMPLETED', _('Completed')
        FAILED = 'FAILED', _('Failed')
        CANCELLED = 'CANCELLED', _('Cancelled')
        REFUNDED = 'REFUNDED', _('Refunded')
        PARTIALLY_REFUNDED = 'PARTIALLY_REFUNDED', _('Partially Refunded')
    
    class Type(models.TextChoices):
        PAYMENT = 'PAYMENT', _('Payment')
        REFUND = 'REFUND', _('Refund')
        CHARGEBACK = 'CHARGEBACK', _('Chargeback')
        ADJUSTMENT = 'ADJUSTMENT', _('Adjustment')
    
    class Gateway(models.TextChoices):
        STRIPE = 'STRIPE', _('Stripe')
        PAYPAL = 'PAYPAL', _('PayPal')
        SQUARE = 'SQUARE', _('Square')
        INTERNAL = 'INTERNAL', _('Internal System')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # User information
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='transactions',
        help_text=_("User who made the transaction")
    )
    
    # Generic foreign key to link to booking or order
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.UUIDField()
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Transaction identification
    transaction_id = models.CharField(
        max_length=100,
        unique=True,
        help_text=_("Unique transaction identifier")
    )
    
    external_transaction_id = models.CharField(
        max_length=200,
        blank=True,
        help_text=_("External payment gateway transaction ID")
    )
    
    # Transaction details
    type = models.CharField(
        max_length=20,
        choices=Type.choices,
        default=Type.PAYMENT,
        help_text=_("Transaction type")
    )
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text=_("Transaction status")
    )
    
    # Payment method and gateway
    payment_method = models.ForeignKey(
        PaymentMethod,
        on_delete=models.PROTECT,
        related_name='transactions',
        help_text=_("Payment method used")
    )
    
    gateway = models.CharField(
        max_length=20,
        choices=Gateway.choices,
        help_text=_("Payment gateway used")
    )
    
    # Amount and currency
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text=_("Transaction amount")
    )
    
    currency = models.CharField(
        max_length=3,
        default='USD',
        help_text=_("Transaction currency")
    )
    
    # Fees
    processing_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Processing fee charged")
    )
    
    net_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Net amount after fees")
    )
    
    # Additional information
    description = models.TextField(
        blank=True,
        help_text=_("Transaction description")
    )
    
    failure_reason = models.TextField(
        blank=True,
        help_text=_("Reason for failure if applicable")
    )
    
    # Gateway response data
    gateway_response = models.JSONField(
        default=dict,
        blank=True,
        help_text=_("Raw gateway response data")
    )
    
    # Metadata
    metadata = models.JSONField(
        default=dict,
        blank=True,
        help_text=_("Additional transaction metadata")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'transactions'
        verbose_name = _('Transaction')
        verbose_name_plural = _('Transactions')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['transaction_id']),
            models.Index(fields=['external_transaction_id']),
            models.Index(fields=['status']),
            models.Index(fields=['gateway']),
            models.Index(fields=['created_at']),
            models.Index(fields=['content_type', 'object_id']),
        ]
    
    def __str__(self):
        return f"Transaction {self.transaction_id} - {self.amount} {self.currency}"
    
    def save(self, *args, **kwargs):
        """Generate transaction ID if not provided and calculate net amount"""
        if not self.transaction_id:
            self.transaction_id = self.generate_transaction_id()
        
        # Calculate net amount
        self.net_amount = self.amount - self.processing_fee
        
        super().save(*args, **kwargs)
    
    @staticmethod
    def generate_transaction_id():
        """Generate unique transaction ID"""
        import random
        import string
        from datetime import datetime
        
        prefix = "TXN"
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        return f"{prefix}{timestamp}{random_suffix}"
    
    def is_successful(self):
        """Check if transaction was successful"""
        return self.status == self.Status.COMPLETED
    
    def can_refund(self):
        """Check if transaction can be refunded"""
        return (self.status == self.Status.COMPLETED and 
                self.type == self.Type.PAYMENT)
    
    def get_refundable_amount(self):
        """Get amount available for refund"""
        if not self.can_refund():
            return Decimal('0.00')
        
        # Calculate total refunded amount
        refunded_amount = self.refunds.filter(
            status=self.Status.COMPLETED
        ).aggregate(
            total=models.Sum('amount')
        )['total'] or Decimal('0.00')
        
        return self.amount - refunded_amount


class Refund(models.Model):
    """
    Transaction refunds
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', _('Pending')
        PROCESSING = 'PROCESSING', _('Processing')
        COMPLETED = 'COMPLETED', _('Completed')
        FAILED = 'FAILED', _('Failed')
        CANCELLED = 'CANCELLED', _('Cancelled')
    
    class Type(models.TextChoices):
        FULL = 'FULL', _('Full Refund')
        PARTIAL = 'PARTIAL', _('Partial Refund')
        CHARGEBACK = 'CHARGEBACK', _('Chargeback')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Original transaction
    transaction = models.ForeignKey(
        Transaction,
        on_delete=models.CASCADE,
        related_name='refunds',
        help_text=_("Original transaction being refunded")
    )
    
    # Refund identification
    refund_id = models.CharField(
        max_length=100,
        unique=True,
        help_text=_("Unique refund identifier")
    )
    
    external_refund_id = models.CharField(
        max_length=200,
        blank=True,
        help_text=_("External payment gateway refund ID")
    )
    
    # Refund details
    type = models.CharField(
        max_length=20,
        choices=Type.choices,
        default=Type.PARTIAL,
        help_text=_("Refund type")
    )
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text=_("Refund status")
    )
    
    # Amount
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text=_("Refund amount")
    )
    
    # Reason and notes
    reason = models.CharField(
        max_length=200,
        help_text=_("Reason for refund")
    )
    
    notes = models.TextField(
        blank=True,
        help_text=_("Additional refund notes")
    )
    
    # Processing information
    processed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='processed_refunds',
        help_text=_("User who processed the refund")
    )
    
    failure_reason = models.TextField(
        blank=True,
        help_text=_("Reason for failure if applicable")
    )
    
    # Gateway response data
    gateway_response = models.JSONField(
        default=dict,
        blank=True,
        help_text=_("Raw gateway response data")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'refunds'
        verbose_name = _('Refund')
        verbose_name_plural = _('Refunds')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['transaction']),
            models.Index(fields=['refund_id']),
            models.Index(fields=['status']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Refund {self.refund_id} - {self.amount} {self.transaction.currency}"
    
    def save(self, *args, **kwargs):
        """Generate refund ID if not provided"""
        if not self.refund_id:
            self.refund_id = self.generate_refund_id()
        super().save(*args, **kwargs)
    
    @staticmethod
    def generate_refund_id():
        """Generate unique refund ID"""
        import random
        import string
        from datetime import datetime
        
        prefix = "REF"
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        return f"{prefix}{timestamp}{random_suffix}"
    
    def is_successful(self):
        """Check if refund was successful"""
        return self.status == self.Status.COMPLETED


class UserPaymentMethod(models.Model):
    """
    User's saved payment methods
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # User information
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='saved_payment_methods',
        help_text=_("User who owns this payment method")
    )
    
    # Payment method
    payment_method = models.ForeignKey(
        PaymentMethod,
        on_delete=models.CASCADE,
        help_text=_("Payment method type")
    )
    
    # Card/Account information (encrypted)
    display_name = models.CharField(
        max_length=100,
        help_text=_("Display name for this payment method")
    )
    
    last_four_digits = models.CharField(
        max_length=4,
        blank=True,
        help_text=_("Last four digits of card/account")
    )
    
    # External references
    external_id = models.CharField(
        max_length=200,
        blank=True,
        help_text=_("External payment gateway ID")
    )
    
    # Status
    is_active = models.BooleanField(
        default=True,
        help_text=_("Payment method is active")
    )
    
    is_default = models.BooleanField(
        default=False,
        help_text=_("Default payment method for user")
    )
    
    # Expiration (for cards)
    expires_at = models.DateField(
        null=True,
        blank=True,
        help_text=_("Expiration date for cards")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_payment_methods'
        verbose_name = _('User Payment Method')
        verbose_name_plural = _('User Payment Methods')
        ordering = ['-is_default', '-created_at']
        unique_together = ['user', 'external_id']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.display_name}"
    
    def save(self, *args, **kwargs):
        """Ensure only one default payment method per user"""
        if self.is_default:
            # Remove default flag from other payment methods
            UserPaymentMethod.objects.filter(
                user=self.user,
                is_default=True
            ).exclude(id=self.id).update(is_default=False)
        
        super().save(*args, **kwargs)
    
    def is_expired(self):
        """Check if payment method is expired"""
        if self.expires_at:
            from datetime import date
            return date.today() > self.expires_at
        return False


# Currency Management Models
class Currency(models.Model):
    """
    Currency model for multi-currency support
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Currency information
    code = models.CharField(
        max_length=3,
        unique=True,
        help_text=_("ISO 4217 currency code (e.g., USD, EUR, SAR)")
    )
    
    name = models.CharField(
        max_length=100,
        help_text=_("Currency name (e.g., US Dollar, Euro, Saudi Riyal)")
    )
    
    symbol = models.CharField(
        max_length=10,
        help_text=_("Currency symbol (e.g., $, €, ﷼)")
    )
    
    # Display settings
    decimal_places = models.PositiveSmallIntegerField(
        default=2,
        help_text=_("Number of decimal places for this currency")
    )
    
    # Status
    is_active = models.BooleanField(
        default=True,
        help_text=_("Whether this currency is active for transactions")
    )
    
    is_base_currency = models.BooleanField(
        default=False,
        help_text=_("Whether this is the base currency for exchange rates")
    )
    
    # Display order
    sort_order = models.PositiveIntegerField(
        default=0,
        help_text=_("Sort order for currency display")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'currencies'
        verbose_name = _('Currency')
        verbose_name_plural = _('Currencies')
        ordering = ['sort_order', 'code']
    
    def __str__(self):
        return f"{self.code} - {self.name}"
    
    def save(self, *args, **kwargs):
        # Ensure only one base currency
        if self.is_base_currency:
            Currency.objects.filter(is_base_currency=True).exclude(pk=self.pk).update(is_base_currency=False)
        super().save(*args, **kwargs)
    
    def format_amount(self, amount):
        """Format amount according to currency settings"""
        if self.decimal_places == 0:
            return f"{self.symbol}{int(amount)}"
        else:
            return f"{self.symbol}{amount:.{self.decimal_places}f}"


class ExchangeRate(models.Model):
    """
    Exchange rates between currencies
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Currency pair
    from_currency = models.ForeignKey(
        Currency,
        on_delete=models.CASCADE,
        related_name='exchange_rates_from',
        help_text=_("Source currency")
    )
    
    to_currency = models.ForeignKey(
        Currency,
        on_delete=models.CASCADE,
        related_name='exchange_rates_to',
        help_text=_("Target currency")
    )
    
    # Exchange rate
    rate = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        validators=[MinValueValidator(Decimal('0.00000001'))],
        help_text=_("Exchange rate from source to target currency")
    )
    
    # Rate metadata
    source = models.CharField(
        max_length=100,
        default='manual',
        help_text=_("Source of exchange rate (e.g., central_bank, api, manual)")
    )
    
    effective_date = models.DateTimeField(
        auto_now_add=True,
        help_text=_("When this rate becomes effective")
    )
    
    expires_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("When this rate expires (null for no expiration)")
    )
    
    # Status
    is_active = models.BooleanField(
        default=True,
        help_text=_("Whether this exchange rate is active")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'exchange_rates'
        verbose_name = _('Exchange Rate')
        verbose_name_plural = _('Exchange Rates')
        unique_together = ['from_currency', 'to_currency', 'effective_date']
        ordering = ['-effective_date']
    
    def __str__(self):
        return f"{self.from_currency.code}/{self.to_currency.code}: {self.rate}"
    
    def is_expired(self):
        """Check if exchange rate is expired"""
        if self.expires_at:
            from django.utils import timezone
            return timezone.now() > self.expires_at
        return False
    
    def convert_amount(self, amount):
        """Convert amount using this exchange rate"""
        return Decimal(str(amount)) * self.rate


class CurrencyConversion(models.Model):
    """
    Track currency conversions for auditing and analytics
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Conversion details
    from_currency = models.ForeignKey(
        Currency,
        on_delete=models.PROTECT,
        related_name='conversions_from'
    )
    
    to_currency = models.ForeignKey(
        Currency,
        on_delete=models.PROTECT,
        related_name='conversions_to'
    )
    
    # Amounts
    from_amount = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        help_text=_("Original amount")
    )
    
    to_amount = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        help_text=_("Converted amount")
    )
    
    # Exchange rate used
    exchange_rate = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        help_text=_("Exchange rate used for conversion")
    )
    
    # Fees
    conversion_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        help_text=_("Fee charged for conversion")
    )
    
    # Reference
    reference_type = models.CharField(
        max_length=50,
        help_text=_("Type of transaction (payment, booking, etc.)")
    )
    
    reference_id = models.CharField(
        max_length=100,
        help_text=_("ID of the related transaction")
    )
    
    # User who initiated conversion
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='currency_conversions'
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'currency_conversions'
        verbose_name = _('Currency Conversion')
        verbose_name_plural = _('Currency Conversions')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.from_amount} {self.from_currency.code} → {self.to_amount} {self.to_currency.code}"
