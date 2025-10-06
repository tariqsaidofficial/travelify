#!/usr/bin/env python
"""
Script to create sample currencies and exchange rates for testing
"""
import os
import sys
import django
from decimal import Decimal
from datetime import datetime, timedelta

# Setup Django
sys.path.append('/Users/sunmarke/Downloads/travelify_project/Travelify/backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travelify.settings.development')
django.setup()

from apps.payments.models import Currency, ExchangeRate

def create_sample_currencies():
    """Create sample currencies"""
    currencies_data = [
        {
            'code': 'USD',
            'name': 'US Dollar',
            'symbol': '$',
            'is_base_currency': True,
            'is_active': True,
            'sort_order': 1,
            'decimal_places': 2
        },
        {
            'code': 'EUR',
            'name': 'Euro',
            'symbol': '€',
            'is_base_currency': False,
            'is_active': True,
            'sort_order': 2,
            'decimal_places': 2
        },
        {
            'code': 'SAR',
            'name': 'Saudi Riyal',
            'symbol': 'ر.س',
            'is_base_currency': False,
            'is_active': True,
            'sort_order': 3,
            'decimal_places': 2
        },
        {
            'code': 'AED',
            'name': 'UAE Dirham',
            'symbol': 'د.إ',
            'is_base_currency': False,
            'is_active': True,
            'sort_order': 4,
            'decimal_places': 2
        },
        {
            'code': 'GBP',
            'name': 'British Pound',
            'symbol': '£',
            'is_base_currency': False,
            'is_active': True,
            'sort_order': 5,
            'decimal_places': 2
        }
    ]
    
    created_currencies = []
    for currency_data in currencies_data:
        currency, created = Currency.objects.get_or_create(
            code=currency_data['code'],
            defaults=currency_data
        )
        if created:
            print(f"✅ Created currency: {currency.code} - {currency.name}")
        else:
            print(f"ℹ️  Currency already exists: {currency.code} - {currency.name}")
        created_currencies.append(currency)
    
    return created_currencies

def create_sample_exchange_rates(currencies):
    """Create sample exchange rates"""
    # Get base currency (USD)
    usd = next(c for c in currencies if c.code == 'USD')
    
    # Exchange rates from USD to other currencies
    rates_data = [
        {'from': 'USD', 'to': 'EUR', 'rate': Decimal('0.85')},
        {'from': 'USD', 'to': 'SAR', 'rate': Decimal('3.75')},
        {'from': 'USD', 'to': 'AED', 'rate': Decimal('3.67')},
        {'from': 'USD', 'to': 'GBP', 'rate': Decimal('0.79')},
        # Reverse rates
        {'from': 'EUR', 'to': 'USD', 'rate': Decimal('1.18')},
        {'from': 'SAR', 'to': 'USD', 'rate': Decimal('0.27')},
        {'from': 'AED', 'to': 'USD', 'rate': Decimal('0.27')},
        {'from': 'GBP', 'to': 'USD', 'rate': Decimal('1.27')},
    ]
    
    currency_dict = {c.code: c for c in currencies}
    
    for rate_data in rates_data:
        from_currency = currency_dict[rate_data['from']]
        to_currency = currency_dict[rate_data['to']]
        
        exchange_rate, created = ExchangeRate.objects.get_or_create(
            from_currency=from_currency,
            to_currency=to_currency,
            defaults={
                'rate': rate_data['rate'],
                'effective_date': datetime.now(),
                'expires_at': datetime.now() + timedelta(days=30),
                'is_active': True
            }
        )
        
        if created:
            print(f"✅ Created exchange rate: {rate_data['from']} → {rate_data['to']} = {rate_data['rate']}")
        else:
            print(f"ℹ️  Exchange rate already exists: {rate_data['from']} → {rate_data['to']} = {exchange_rate.rate}")

def main():
    print("🚀 Creating sample currencies and exchange rates...")
    print("=" * 50)
    
    # Create currencies
    currencies = create_sample_currencies()
    print()
    
    # Create exchange rates
    create_sample_exchange_rates(currencies)
    print()
    
    print("=" * 50)
    print("✅ Sample data created successfully!")
    print(f"📊 Total currencies: {Currency.objects.count()}")
    print(f"📊 Total exchange rates: {ExchangeRate.objects.count()}")
    print()
    print("🌐 You can now view them in Django Admin:")
    print("   - Currencies: http://127.0.0.1:8000/admin/payments/currency/")
    print("   - Exchange Rates: http://127.0.0.1:8000/admin/payments/exchangerate/")

if __name__ == '__main__':
    main()
