"""
Currency Management Models
"""
import uuid
from decimal import Decimal
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from core.models import BaseModel


class Currency(BaseModel):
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
        validators=[MinValueValidator(0), MaxValueValidator(4)],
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


class ExchangeRate(BaseModel):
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
        default=timezone.now,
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
            return timezone.now() > self.expires_at
        return False
    
    def convert_amount(self, amount):
        """Convert amount using this exchange rate"""
        return Decimal(str(amount)) * self.rate


class ExchangeRateHistory(BaseModel):
    """
    Historical exchange rates for analytics and reporting
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Currency pair
    from_currency = models.ForeignKey(
        Currency,
        on_delete=models.CASCADE,
        related_name='rate_history_from'
    )
    
    to_currency = models.ForeignKey(
        Currency,
        on_delete=models.CASCADE,
        related_name='rate_history_to'
    )
    
    # Rate data
    rate = models.DecimalField(max_digits=20, decimal_places=8)
    date = models.DateField()
    
    # Daily statistics
    open_rate = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    high_rate = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    low_rate = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    close_rate = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    
    # Volume and metadata
    volume = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        null=True,
        blank=True,
        help_text=_("Trading volume for this currency pair")
    )
    
    source = models.CharField(max_length=100, default='api')
    
    class Meta:
        db_table = 'exchange_rate_history'
        verbose_name = _('Exchange Rate History')
        verbose_name_plural = _('Exchange Rate History')
        unique_together = ['from_currency', 'to_currency', 'date']
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.from_currency.code}/{self.to_currency.code} - {self.date}: {self.rate}"


class CurrencyConversion(BaseModel):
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
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='currency_conversions'
    )
    
    class Meta:
        db_table = 'currency_conversions'
        verbose_name = _('Currency Conversion')
        verbose_name_plural = _('Currency Conversions')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.from_amount} {self.from_currency.code} → {self.to_amount} {self.to_currency.code}"
