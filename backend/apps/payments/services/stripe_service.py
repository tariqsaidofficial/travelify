"""
Stripe Payment Service - Complete implementation for Stripe payment processing
"""
import stripe
import logging
from decimal import Decimal
from typing import Dict, Optional, Any
from django.conf import settings
from django.core.exceptions import ValidationError
from ..models import Transaction, PaymentMethod

logger = logging.getLogger(__name__)

# Configure Stripe API key
stripe.api_key = getattr(settings, 'STRIPE_SECRET_KEY', None)


class StripeService:
    """
    Service class for handling Stripe payment operations
    """
    
    def __init__(self):
        """
        Initialize Stripe service with API key validation
        """
        if not stripe.api_key:
            logger.error("Stripe API key not configured")
            raise ValidationError("Stripe API key is required")
    
    def create_payment_intent(self, amount: Decimal, currency: str = 'usd', 
                            customer_id: Optional[str] = None, 
                            metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Create a payment intent with Stripe
        
        Args:
            amount: Payment amount in smallest currency unit (cents)
            currency: Currency code (default: 'usd')
            customer_id: Stripe customer ID (optional)
            metadata: Additional metadata for the payment
            
        Returns:
            Dict containing payment intent data
        """
        try:
            # Convert amount to cents (Stripe expects smallest currency unit)
            amount_cents = int(amount * 100)
            
            payment_intent_data = {
                'amount': amount_cents,
                'currency': currency,
                'metadata': metadata or {},
                'automatic_payment_methods': {
                    'enabled': True,
                },
            }
            
            if customer_id:
                payment_intent_data['customer'] = customer_id
            
            payment_intent = stripe.PaymentIntent.create(**payment_intent_data)
            
            logger.info(f"Payment intent created: {payment_intent.id}")
            return {
                'id': payment_intent.id,
                'client_secret': payment_intent.client_secret,
                'amount': amount,
                'currency': currency,
                'status': payment_intent.status,
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error creating payment intent: {str(e)}")
            raise ValidationError(f"Payment intent creation failed: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error creating payment intent: {str(e)}")
            raise ValidationError(f"Payment processing error: {str(e)}")
    
    def confirm_payment(self, payment_intent_id: str, 
                       payment_method_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Confirm a payment intent
        
        Args:
            payment_intent_id: Stripe payment intent ID
            payment_method_id: Payment method ID (optional)
            
        Returns:
            Dict containing confirmation result
        """
        try:
            confirm_data = {}
            if payment_method_id:
                confirm_data['payment_method'] = payment_method_id
            
            payment_intent = stripe.PaymentIntent.confirm(
                payment_intent_id, 
                **confirm_data
            )
            
            logger.info(f"Payment confirmed: {payment_intent.id}")
            return {
                'id': payment_intent.id,
                'status': payment_intent.status,
                'amount_received': payment_intent.amount_received / 100,  # Convert back to dollars
                'currency': payment_intent.currency,
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error confirming payment: {str(e)}")
            raise ValidationError(f"Payment confirmation failed: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error confirming payment: {str(e)}")
            raise ValidationError(f"Payment confirmation error: {str(e)}")
    
    def create_refund(self, payment_intent_id: str, amount: Optional[Decimal] = None,
                     reason: str = 'requested_by_customer') -> Dict[str, Any]:
        """
        Create a refund for a payment
        
        Args:
            payment_intent_id: Stripe payment intent ID
            amount: Refund amount (optional, defaults to full refund)
            reason: Refund reason
            
        Returns:
            Dict containing refund data
        """
        try:
            refund_data = {
                'payment_intent': payment_intent_id,
                'reason': reason,
            }
            
            if amount:
                refund_data['amount'] = int(amount * 100)  # Convert to cents
            
            refund = stripe.Refund.create(**refund_data)
            
            logger.info(f"Refund created: {refund.id}")
            return {
                'id': refund.id,
                'amount': refund.amount / 100,  # Convert back to dollars
                'currency': refund.currency,
                'status': refund.status,
                'reason': refund.reason,
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error creating refund: {str(e)}")
            raise ValidationError(f"Refund creation failed: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error creating refund: {str(e)}")
            raise ValidationError(f"Refund processing error: {str(e)}")
    
    def get_payment_status(self, payment_intent_id: str) -> Dict[str, Any]:
        """
        Get payment status from Stripe
        
        Args:
            payment_intent_id: Stripe payment intent ID
            
        Returns:
            Dict containing payment status information
        """
        try:
            payment_intent = stripe.PaymentIntent.retrieve(payment_intent_id)
            
            return {
                'id': payment_intent.id,
                'status': payment_intent.status,
                'amount': payment_intent.amount / 100,
                'currency': payment_intent.currency,
                'created': payment_intent.created,
                'metadata': payment_intent.metadata,
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error retrieving payment: {str(e)}")
            raise ValidationError(f"Payment retrieval failed: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error retrieving payment: {str(e)}")
            raise ValidationError(f"Payment retrieval error: {str(e)}")
    
    def create_customer(self, email: str, name: Optional[str] = None, 
                       metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Create a Stripe customer
        
        Args:
            email: Customer email
            name: Customer name (optional)
            metadata: Additional metadata
            
        Returns:
            Dict containing customer data
        """
        try:
            customer_data = {
                'email': email,
                'metadata': metadata or {},
            }
            
            if name:
                customer_data['name'] = name
            
            customer = stripe.Customer.create(**customer_data)
            
            logger.info(f"Customer created: {customer.id}")
            return {
                'id': customer.id,
                'email': customer.email,
                'name': customer.name,
                'created': customer.created,
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Stripe error creating customer: {str(e)}")
            raise ValidationError(f"Customer creation failed: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error creating customer: {str(e)}")
            raise ValidationError(f"Customer creation error: {str(e)}")
    
    def handle_webhook(self, payload: str, sig_header: str) -> Dict[str, Any]:
        """
        Handle Stripe webhook events
        
        Args:
            payload: Webhook payload
            sig_header: Stripe signature header
            
        Returns:
            Dict containing event data
        """
        try:
            endpoint_secret = getattr(settings, 'STRIPE_WEBHOOK_SECRET', None)
            if not endpoint_secret:
                raise ValidationError("Stripe webhook secret not configured")
            
            event = stripe.Webhook.construct_event(
                payload, sig_header, endpoint_secret
            )
            
            logger.info(f"Webhook event received: {event['type']}")
            
            # Handle different event types
            if event['type'] == 'payment_intent.succeeded':
                payment_intent = event['data']['object']
                # Update transaction status in database
                self._handle_payment_success(payment_intent)
            
            elif event['type'] == 'payment_intent.payment_failed':
                payment_intent = event['data']['object']
                # Update transaction status in database
                self._handle_payment_failure(payment_intent)
            
            return {
                'event_type': event['type'],
                'event_id': event['id'],
                'processed': True,
            }
            
        except stripe.error.SignatureVerificationError as e:
            logger.error(f"Webhook signature verification failed: {str(e)}")
            raise ValidationError("Invalid webhook signature")
        except Exception as e:
            logger.error(f"Webhook processing error: {str(e)}")
            raise ValidationError(f"Webhook processing failed: {str(e)}")
    
    def _handle_payment_success(self, payment_intent: Dict) -> None:
        """
        Handle successful payment webhook
        """
        try:
            # Update transaction status in database
            transaction = Transaction.objects.filter(
                stripe_payment_intent_id=payment_intent['id']
            ).first()
            
            if transaction:
                transaction.status = Transaction.Status.COMPLETED
                transaction.save(update_fields=['status'])
                logger.info(f"Transaction {transaction.id} marked as completed")
            
        except Exception as e:
            logger.error(f"Error handling payment success: {str(e)}")
    
    def _handle_payment_failure(self, payment_intent: Dict) -> None:
        """
        Handle failed payment webhook
        """
        try:
            # Update transaction status in database
            transaction = Transaction.objects.filter(
                stripe_payment_intent_id=payment_intent['id']
            ).first()
            
            if transaction:
                transaction.status = Transaction.Status.FAILED
                transaction.save(update_fields=['status'])
                logger.info(f"Transaction {transaction.id} marked as failed")
            
        except Exception as e:
            logger.error(f"Error handling payment failure: {str(e)}")
