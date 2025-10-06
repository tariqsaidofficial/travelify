"""
PayPal Payment Service - Complete implementation for PayPal payment processing
"""
import logging
from decimal import Decimal
from typing import Dict, Optional, Any
from django.conf import settings
from django.core.exceptions import ValidationError
from ..models import Transaction

logger = logging.getLogger(__name__)

try:
    import paypalrestsdk
    PAYPAL_AVAILABLE = True
except ImportError:
    PAYPAL_AVAILABLE = False
    logger.warning("PayPal SDK not installed. Install with: pip install paypalrestsdk")


class PayPalService:
    """
    Service class for handling PayPal payment operations
    """
    
    def __init__(self):
        """
        Initialize PayPal service with API credentials
        """
        if not PAYPAL_AVAILABLE:
            raise ValidationError("PayPal SDK is not installed")
        
        # Configure PayPal SDK
        paypalrestsdk.configure({
            "mode": getattr(settings, 'PAYPAL_MODE', 'sandbox'),  # sandbox or live
            "client_id": getattr(settings, 'PAYPAL_CLIENT_ID', None),
            "client_secret": getattr(settings, 'PAYPAL_CLIENT_SECRET', None)
        })
        
        if not getattr(settings, 'PAYPAL_CLIENT_ID', None) or not getattr(settings, 'PAYPAL_CLIENT_SECRET', None):
            logger.error("PayPal credentials not configured")
            raise ValidationError("PayPal credentials are required")
    
    def create_payment(self, amount: Decimal, currency: str = 'USD', 
                      description: str = 'Payment', return_url: str = None,
                      cancel_url: str = None) -> Dict[str, Any]:
        """
        Create a PayPal payment
        
        Args:
            amount: Payment amount
            currency: Currency code (default: 'USD')
            description: Payment description
            return_url: URL to redirect after successful payment
            cancel_url: URL to redirect after cancelled payment
            
        Returns:
            Dict containing payment data
        """
        try:
            payment = paypalrestsdk.Payment({
                "intent": "sale",
                "payer": {
                    "payment_method": "paypal"
                },
                "redirect_urls": {
                    "return_url": return_url or f"{getattr(settings, 'FRONTEND_URL', 'http://localhost:3000')}/payment/success",
                    "cancel_url": cancel_url or f"{getattr(settings, 'FRONTEND_URL', 'http://localhost:3000')}/payment/cancel"
                },
                "transactions": [{
                    "item_list": {
                        "items": [{
                            "name": description,
                            "sku": "001",
                            "price": str(amount),
                            "currency": currency,
                            "quantity": 1
                        }]
                    },
                    "amount": {
                        "total": str(amount),
                        "currency": currency
                    },
                    "description": description
                }]
            })
            
            if payment.create():
                logger.info(f"PayPal payment created: {payment.id}")
                
                # Get approval URL
                approval_url = None
                for link in payment.links:
                    if link.rel == "approval_url":
                        approval_url = link.href
                        break
                
                return {
                    'id': payment.id,
                    'approval_url': approval_url,
                    'amount': amount,
                    'currency': currency,
                    'status': payment.state,
                }
            else:
                logger.error(f"PayPal payment creation failed: {payment.error}")
                raise ValidationError(f"Payment creation failed: {payment.error}")
                
        except Exception as e:
            logger.error(f"Error creating PayPal payment: {str(e)}")
            raise ValidationError(f"Payment processing error: {str(e)}")
    
    def execute_payment(self, payment_id: str, payer_id: str) -> Dict[str, Any]:
        """
        Execute a PayPal payment after user approval
        
        Args:
            payment_id: PayPal payment ID
            payer_id: PayPal payer ID
            
        Returns:
            Dict containing execution result
        """
        try:
            payment = paypalrestsdk.Payment.find(payment_id)
            
            if payment.execute({"payer_id": payer_id}):
                logger.info(f"PayPal payment executed: {payment.id}")
                
                # Get transaction details
                transaction = payment.transactions[0]
                related_resources = transaction.related_resources[0]
                sale = related_resources.sale
                
                return {
                    'id': payment.id,
                    'status': payment.state,
                    'amount': float(transaction.amount.total),
                    'currency': transaction.amount.currency,
                    'sale_id': sale.id,
                    'payer_email': payment.payer.payer_info.email,
                }
            else:
                logger.error(f"PayPal payment execution failed: {payment.error}")
                raise ValidationError(f"Payment execution failed: {payment.error}")
                
        except Exception as e:
            logger.error(f"Error executing PayPal payment: {str(e)}")
            raise ValidationError(f"Payment execution error: {str(e)}")
    
    def create_refund(self, sale_id: str, amount: Optional[Decimal] = None) -> Dict[str, Any]:
        """
        Create a refund for a PayPal payment
        
        Args:
            sale_id: PayPal sale ID
            amount: Refund amount (optional, defaults to full refund)
            
        Returns:
            Dict containing refund data
        """
        try:
            sale = paypalrestsdk.Sale.find(sale_id)
            
            refund_data = {}
            if amount:
                refund_data = {
                    "amount": {
                        "total": str(amount),
                        "currency": "USD"
                    }
                }
            
            refund = sale.refund(refund_data)
            
            if refund.success():
                logger.info(f"PayPal refund created: {refund.id}")
                return {
                    'id': refund.id,
                    'amount': float(refund.amount.total),
                    'currency': refund.amount.currency,
                    'status': refund.state,
                    'sale_id': sale_id,
                }
            else:
                logger.error(f"PayPal refund creation failed: {refund.error}")
                raise ValidationError(f"Refund creation failed: {refund.error}")
                
        except Exception as e:
            logger.error(f"Error creating PayPal refund: {str(e)}")
            raise ValidationError(f"Refund processing error: {str(e)}")
    
    def get_payment_details(self, payment_id: str) -> Dict[str, Any]:
        """
        Get PayPal payment details
        
        Args:
            payment_id: PayPal payment ID
            
        Returns:
            Dict containing payment details
        """
        try:
            payment = paypalrestsdk.Payment.find(payment_id)
            
            transaction = payment.transactions[0] if payment.transactions else None
            
            return {
                'id': payment.id,
                'status': payment.state,
                'amount': float(transaction.amount.total) if transaction else 0,
                'currency': transaction.amount.currency if transaction else 'USD',
                'created': payment.create_time,
                'updated': payment.update_time,
            }
            
        except Exception as e:
            logger.error(f"Error getting PayPal payment details: {str(e)}")
            raise ValidationError(f"Payment details retrieval error: {str(e)}")
