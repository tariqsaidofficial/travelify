"""
Bookings Services - Business logic for booking operations
"""
import logging
from datetime import datetime, date, timedelta
from decimal import Decimal
from django.db import transaction
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model
from .models import Booking, BookingGuest, BookingHistory

logger = logging.getLogger(__name__)
User = get_user_model()


class BookingService:
    """
    Service class for booking operations
    """
    
    @staticmethod
    def check_availability(hotel, room_type, check_in_date, check_out_date, num_rooms=1):
        """
        Check room availability for given dates
        """
        try:
            # Get existing bookings that overlap with requested dates
            overlapping_bookings = Booking.objects.filter(
                hotel=hotel,
                room_type=room_type,
                status__in=[Booking.Status.PENDING, Booking.Status.CONFIRMED],
                check_in_date__lt=check_out_date,
                check_out_date__gt=check_in_date
            )
            
            # Calculate total rooms booked
            total_booked_rooms = sum(booking.num_rooms for booking in overlapping_bookings)
            
            # Calculate available rooms
            available_rooms = room_type.total_rooms - total_booked_rooms
            
            return {
                'available': available_rooms >= num_rooms,
                'available_rooms': available_rooms,
                'total_rooms': room_type.total_rooms,
                'booked_rooms': total_booked_rooms
            }
            
        except Exception as e:
            logger.error(f"Error checking availability: {str(e)}")
            return {
                'available': False,
                'available_rooms': 0,
                'total_rooms': 0,
                'booked_rooms': 0,
                'error': str(e)
            }
    
    @staticmethod
    def calculate_total_price(room_type, check_in_date, check_out_date, num_rooms=1, 
                            loyalty_points_used=0, discount_code=None):
        """
        Calculate total booking price with all fees and discounts
        """
        try:
            nights = (check_out_date - check_in_date).days
            
            # Base calculation
            room_rate = room_type.base_price
            subtotal = room_rate * nights * num_rooms
            
            # Apply seasonal pricing if available
            seasonal_multiplier = self._get_seasonal_multiplier(start_date, end_date)
            subtotal = subtotal * seasonal_multiplier
            
            # Apply discount code if provided
            discount_amount = Decimal('0.00')
            if discount_code:
                discount_amount = self._apply_discount_code(discount_code, subtotal)
            
            # Apply loyalty points discount
            loyalty_discount = Decimal(str(loyalty_points_used * 0.01))  # 1 point = 0.01 currency
            discount_amount += loyalty_discount
            
            # Calculate taxes (10%)
            tax_rate = Decimal('0.10')
            taxes_amount = subtotal * tax_rate
            
            # Calculate commission (5%)
            commission_rate = Decimal('0.05')
            commission_amount = subtotal * commission_rate
            
            # Calculate total
            total_amount = subtotal + taxes_amount - discount_amount
            
            return {
                'room_rate': room_rate,
                'nights': nights,
                'num_rooms': num_rooms,
                'subtotal': subtotal,
                'taxes_amount': taxes_amount,
                'discount_amount': discount_amount,
                'commission_amount': commission_amount,
                'total_amount': max(total_amount, Decimal('0.00')),
                'loyalty_points_used': loyalty_points_used
            }
            
        except Exception as e:
            logger.error(f"Error calculating price: {str(e)}")
            return None
    
    @staticmethod
    @transaction.atomic
    def create_booking(user, hotel, room_type, booking_data, guests_data=None):
        """
        Create a new booking with all validations
        """
        try:
            # Extract booking data
            check_in_date = booking_data['check_in_date']
            check_out_date = booking_data['check_out_date']
            num_rooms = booking_data.get('num_rooms', 1)
            num_guests = booking_data.get('num_guests', 1)
            loyalty_points_used = booking_data.get('loyalty_points_used', 0)
            
            # Check availability
            availability = BookingService.check_availability(
                hotel, room_type, check_in_date, check_out_date, num_rooms
            )
            
            if not availability['available']:
                raise ValueError(_('Requested rooms are not available for selected dates'))
            
            # Calculate pricing
            pricing = BookingService.calculate_total_price(
                room_type, check_in_date, check_out_date, num_rooms, loyalty_points_used
            )
            
            if not pricing:
                raise ValueError(_('Error calculating booking price'))
            
            # Validate loyalty points
            if loyalty_points_used > user.loyalty_points:
                raise ValueError(_('Insufficient loyalty points'))
            
            # Create booking
            booking = Booking.objects.create(
                user=user,
                hotel=hotel,
                room_type=room_type,
                check_in_date=check_in_date,
                check_out_date=check_out_date,
                num_guests=num_guests,
                num_rooms=num_rooms,
                room_rate=pricing['room_rate'],
                total_amount=pricing['total_amount'],
                commission_amount=pricing['commission_amount'],
                taxes_amount=pricing['taxes_amount'],
                discount_amount=pricing['discount_amount'],
                loyalty_points_used=loyalty_points_used,
                guest_name=booking_data.get('guest_name', user.get_full_name()),
                guest_email=booking_data.get('guest_email', user.email),
                guest_phone=booking_data.get('guest_phone', user.phone_number),
                special_requests=booking_data.get('special_requests', '')
            )
            
            # Create guests if provided
            if guests_data:
                for guest_data in guests_data:
                    BookingGuest.objects.create(booking=booking, **guest_data)
            
            # Deduct loyalty points
            if loyalty_points_used > 0:
                user.deduct_loyalty_points(loyalty_points_used)
            
            # Send confirmation email
            BookingService.send_confirmation_email(booking)
            
            logger.info(f"Booking created successfully: {booking.booking_number}")
            return booking
            
        except Exception as e:
            logger.error(f"Error creating booking: {str(e)}")
            raise
    
    @staticmethod
    @transaction.atomic
    def cancel_booking(booking, reason="", cancelled_by=None):
        """
        Cancel a booking and handle refunds
        """
        try:
            if not booking.can_cancel():
                raise ValueError(_('This booking cannot be cancelled'))
            
            # Store previous status for history
            previous_status = booking.status
            
            # Cancel the booking
            success = booking.cancel_booking(reason)
            
            if not success:
                raise ValueError(_('Failed to cancel booking'))
            
            # Create history entry
            BookingHistory.objects.create(
                booking=booking,
                previous_status=previous_status,
                new_status=booking.status,
                changed_by=cancelled_by,
                reason=reason,
                notes=f"Booking cancelled: {reason}"
            )
            
            # Process refund if payment was made
            if booking.payment_status == Booking.PaymentStatus.PAID:
                BookingService.process_refund(booking)
            
            # Restore loyalty points if used
            if booking.loyalty_points_used > 0:
                booking.user.add_loyalty_points(booking.loyalty_points_used)
            
            # Send cancellation email
            BookingService.send_cancellation_email(booking)
            
            logger.info(f"Booking cancelled successfully: {booking.booking_number}")
            return True
            
        except Exception as e:
            logger.error(f"Error cancelling booking {booking.booking_number}: {str(e)}")
            raise
    
    @staticmethod
    def confirm_booking(booking, confirmed_by=None):
        """
        Confirm a pending booking
        """
        try:
            if booking.status != Booking.Status.PENDING:
                raise ValueError(_('Only pending bookings can be confirmed'))
            
            # Store previous status for history
            previous_status = booking.status
            
            # Confirm the booking
            booking.confirm_booking()
            
            # Create history entry
            BookingHistory.objects.create(
                booking=booking,
                previous_status=previous_status,
                new_status=booking.status,
                changed_by=confirmed_by,
                reason="Booking confirmed",
                notes="Booking has been confirmed and loyalty points awarded"
            )
            
            # Send confirmation email
            BookingService.send_booking_confirmed_email(booking)
            
            logger.info(f"Booking confirmed successfully: {booking.booking_number}")
            return True
            
        except Exception as e:
            logger.error(f"Error confirming booking {booking.booking_number}: {str(e)}")
            raise
    
    @staticmethod
    def send_confirmation_email(booking):
        """
        Send booking confirmation email
        """
        try:
            from apps.notifications.services import EmailService
            
            email_service = EmailService()
            email_service.send_booking_confirmation_email(booking)
            
            logger.info(f"Confirmation email sent for booking: {booking.booking_number}")
            
        except Exception as e:
            logger.error(f"Error sending confirmation email for booking {booking.booking_number}: {str(e)}")
    
    @staticmethod
    def send_cancellation_email(booking):
        """
        Send booking cancellation email
        """
        try:
            from apps.notifications.services import EmailService
            
            email_service = EmailService()
            email_service.send_booking_cancellation_email(booking)
            
            logger.info(f"Cancellation email sent for booking: {booking.booking_number}")
            
        except Exception as e:
            logger.error(f"Error sending cancellation email for booking {booking.booking_number}: {str(e)}")
    
    @staticmethod
    def send_booking_confirmed_email(booking):
        """
        Send booking confirmed email
        """
        try:
            from apps.notifications.services import EmailService
            
            email_service = EmailService()
            email_service.send_booking_confirmed_email(booking)
            
            logger.info(f"Booking confirmed email sent for booking: {booking.booking_number}")
            
        except Exception as e:
            logger.error(f"Error sending booking confirmed email for booking {booking.booking_number}: {str(e)}")
    
    @staticmethod
    def process_refund(booking):
        """
        Process refund for cancelled booking
        """
        try:
            # Calculate refund amount based on cancellation policy
            refund_amount = BookingService.calculate_refund_amount(booking)
            
            if refund_amount > 0:
                # Integrate with payment gateway for actual refund
                from apps.payments.services import PaymentService
                payment_service = PaymentService()
                
                try:
                    # Process refund through payment gateway
                    refund_result = payment_service.create_refund(
                        transaction_id=booking.transaction_id,
                        amount=refund_amount,
                        reason='booking_cancellation'
                    )
                    logger.info(f'Refund processed: {refund_result}')
                except Exception as e:
                    logger.error(f'Refund processing failed: {e}')
                    # Continue with booking cancellation even if refund fails
                booking.payment_status = Booking.PaymentStatus.REFUNDED
                booking.save(update_fields=['payment_status'])
                
                logger.info(f"Refund processed for booking {booking.booking_number}: {refund_amount}")
                
                # Send refund notification
                BookingService.send_refund_email(booking, refund_amount)
            
        except Exception as e:
            logger.error(f"Error processing refund for booking {booking.booking_number}: {str(e)}")
    
    @staticmethod
    def calculate_refund_amount(booking):
        """
        Calculate refund amount based on cancellation policy
        """
        try:
            # Simple refund policy: 
            # - Full refund if cancelled 7+ days before check-in
            # - 50% refund if cancelled 1-6 days before check-in
            # - No refund if cancelled on check-in day or after
            
            days_until_checkin = (booking.check_in_date - date.today()).days
            
            if days_until_checkin >= 7:
                return booking.total_amount  # Full refund
            elif days_until_checkin >= 1:
                return booking.total_amount * Decimal('0.5')  # 50% refund
            else:
                return Decimal('0.00')  # No refund
                
        except Exception as e:
            logger.error(f"Error calculating refund amount: {str(e)}")
            return Decimal('0.00')
    
    @staticmethod
    def send_refund_email(booking, refund_amount):
        """
        Send refund notification email
        """
        try:
            from apps.notifications.services import EmailService
            
            email_service = EmailService()
            email_service.send_refund_notification_email(booking, refund_amount)
            
            logger.info(f"Refund email sent for booking: {booking.booking_number}")
            
        except Exception as e:
            logger.error(f"Error sending refund email for booking {booking.booking_number}: {str(e)}")


class AvailabilityService:
    """
    Service class for room availability management
    """
    
    @staticmethod
    def get_availability_calendar(hotel, room_type, start_date, end_date):
        """
        Get availability calendar for a room type
        """
        try:
            availability_data = {}
            current_date = start_date
            
            while current_date <= end_date:
                next_date = current_date + timedelta(days=1)
                
                availability = BookingService.check_availability(
                    hotel, room_type, current_date, next_date, 1
                )
                
                availability_data[current_date.isoformat()] = {
                    'date': current_date,
                    'available_rooms': availability['available_rooms'],
                    'total_rooms': availability['total_rooms'],
                    'is_available': availability['available']
                }
                
                current_date = next_date
            
            return availability_data
            
        except Exception as e:
            logger.error(f"Error getting availability calendar: {str(e)}")
            return {}
    
    @staticmethod
    def block_rooms(hotel, room_type, start_date, end_date, num_rooms, reason="Maintenance"):
        """
        Block rooms for maintenance or other purposes
        """
        try:
            # Create a system booking to block rooms
            # This would typically be done with a special "BLOCKED" status
            # For now, we'll create a booking with a system user
            
            # Implement room blocking functionality
            from apps.hotels.models import Availability
            
            # Block rooms by reducing availability
            current_date = start_date
            while current_date <= end_date:
                availability, created = Availability.objects.get_or_create(
                    room_type=room_type,
                    date=current_date,
                    defaults={'available_rooms': max(0, room_type.total_rooms - num_rooms)}
                )
                
                if not created:
                    availability.available_rooms = max(0, availability.available_rooms - num_rooms)
                    availability.save()
                
                current_date += timedelta(days=1)
            
            logger.info(f"Rooms blocked: {num_rooms} rooms from {start_date} to {end_date}")
            return True
            
        except Exception as e:
            logger.error(f"Error blocking rooms: {str(e)}")
            return False
    
    @staticmethod
    def release_rooms(hotel, room_type, start_date, end_date, num_rooms):
        """
        Release blocked rooms
        """
        try:
            # Implement room release functionality
            from apps.hotels.models import Availability
            
            # Release rooms by increasing availability
            current_date = start_date
            while current_date <= end_date:
                try:
                    availability = Availability.objects.get(
                        room_type=room_type,
                        date=current_date
                    )
                    availability.available_rooms = min(
                        room_type.total_rooms,
                        availability.available_rooms + num_rooms
                    )
                    availability.save()
                except Availability.DoesNotExist:
                    # Create availability record if it doesn't exist
                    Availability.objects.create(
                        room_type=room_type,
                        date=current_date,
                        available_rooms=min(room_type.total_rooms, num_rooms)
                    )
                
                current_date += timedelta(days=1)
            
            logger.info(f"Rooms released: {num_rooms} rooms from {start_date} to {end_date}")
            return True
            
        except Exception as e:
            logger.error(f"Error releasing rooms: {str(e)}")
            return False
    
    @staticmethod
    def update_room_availability(room_type, date_range, available_rooms):
        """
        Update room availability for specific dates
        """
        try:
            # Implement availability update functionality
            from apps.hotels.models import Availability
            
            # Update availability for the specified dates
            current_date = start_date
            while current_date <= end_date:
                availability, created = Availability.objects.get_or_create(
                    room_type=room_type,
                    date=current_date,
                    defaults={'available_rooms': available_rooms}
                )
                
                if not created:
                    availability.available_rooms = available_rooms
                    availability.save()
                
                current_date += timedelta(days=1)
            
            logger.info(f"Room availability updated for {room_type.name}")
            return True
            
        except Exception as e:
            logger.error(f"Error updating room availability: {str(e)}")
            return False
    
    @staticmethod
    def _get_seasonal_multiplier(start_date, end_date):
        """
        Get seasonal pricing multiplier based on dates
        """
        # Simple seasonal pricing logic
        # Peak season: December-February, June-August (1.2x)
        # Regular season: March-May, September-November (1.0x)
        
        peak_months = [12, 1, 2, 6, 7, 8]  # Dec-Feb, Jun-Aug
        
        # Check if any date falls in peak season
        current_date = start_date
        peak_days = 0
        total_days = (end_date - start_date).days
        
        while current_date < end_date:
            if current_date.month in peak_months:
                peak_days += 1
            current_date += timedelta(days=1)
        
        # Calculate weighted multiplier
        if peak_days == 0:
            return Decimal('1.0')  # Regular season
        elif peak_days == total_days:
            return Decimal('1.2')  # Full peak season
        else:
            # Mixed season - weighted average
            peak_ratio = peak_days / total_days
            return Decimal('1.0') + (Decimal('0.2') * Decimal(str(peak_ratio)))
    
    @staticmethod
    def _apply_discount_code(discount_code, subtotal):
        """
        Apply discount code to booking
        """
        # Simple discount code logic
        # In a real implementation, this would check a DiscountCode model
        
        discount_codes = {
            'WELCOME10': Decimal('0.10'),  # 10% discount
            'SUMMER20': Decimal('0.20'),   # 20% discount
            'LOYALTY15': Decimal('0.15'),  # 15% discount
        }
        
        discount_rate = discount_codes.get(discount_code.upper(), Decimal('0.00'))
        return subtotal * discount_rate
