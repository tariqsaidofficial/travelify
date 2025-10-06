"""
Notification Celery Tasks - Asynchronous notification processing
"""
import logging
from typing import List, Dict, Any, Optional
from celery import shared_task
from django.contrib.auth import get_user_model
from .services import EmailService, PushNotificationService, NotificationService, SMSService
from .models import Notification

User = get_user_model()
logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3)
def send_email_task(self, subject: str, message: str, recipient_list: List[str], 
                   from_email: Optional[str] = None, html_message: Optional[str] = None):
    """
    Asynchronous task to send email
    """
    try:
        success = EmailService.send_email(
            subject=subject,
            message=message,
            recipient_list=recipient_list,
            from_email=from_email,
            html_message=html_message
        )
        
        if not success:
            raise Exception("Email sending failed")
            
        logger.info(f"Email task completed successfully for {len(recipient_list)} recipients")
        return {"status": "success", "recipients": len(recipient_list)}
        
    except Exception as exc:
        logger.error(f"Email task failed: {exc}")
        if self.request.retries < self.max_retries:
            raise self.retry(countdown=60 * (2 ** self.request.retries), exc=exc)
        else:
            logger.error(f"Email task failed permanently after {self.max_retries} retries")
            return {"status": "failed", "error": str(exc)}


@shared_task(bind=True, max_retries=3)
def send_template_email_task(self, template_name: str, context: Dict[str, Any], 
                           recipient_list: List[str], from_email: Optional[str] = None):
    """
    Asynchronous task to send template email
    """
    try:
        success = EmailService.send_template_email(
            template_name=template_name,
            context=context,
            recipient_list=recipient_list,
            from_email=from_email
        )
        
        if not success:
            raise Exception("Template email sending failed")
            
        logger.info(f"Template email task completed successfully: {template_name}")
        return {"status": "success", "template": template_name, "recipients": len(recipient_list)}
        
    except Exception as exc:
        logger.error(f"Template email task failed: {exc}")
        if self.request.retries < self.max_retries:
            raise self.retry(countdown=60 * (2 ** self.request.retries), exc=exc)
        else:
            logger.error(f"Template email task failed permanently after {self.max_retries} retries")
            return {"status": "failed", "error": str(exc)}


@shared_task(bind=True, max_retries=3)
def send_push_notification_task(self, user_id: str, title: str, body: str, 
                               data: Optional[Dict[str, Any]] = None, 
                               device_token: Optional[str] = None):
    """
    Asynchronous task to send push notification
    """
    try:
        user = User.objects.get(id=user_id)
        success = PushNotificationService.send_push_notification(
            user=user,
            title=title,
            body=body,
            data=data,
            device_token=device_token
        )
        
        if not success:
            raise Exception("Push notification sending failed")
            
        logger.info(f"Push notification task completed successfully for user {user.username}")
        return {"status": "success", "user_id": user_id}
        
    except User.DoesNotExist:
        logger.error(f"User with ID {user_id} not found")
        return {"status": "failed", "error": "User not found"}
    except Exception as exc:
        logger.error(f"Push notification task failed: {exc}")
        if self.request.retries < self.max_retries:
            raise self.retry(countdown=30 * (2 ** self.request.retries), exc=exc)
        else:
            logger.error(f"Push notification task failed permanently after {self.max_retries} retries")
            return {"status": "failed", "error": str(exc)}


@shared_task(bind=True, max_retries=3)
def send_sms_task(self, phone_number: str, message: str):
    """
    Asynchronous task to send SMS
    """
    try:
        success = SMSService.send_sms(phone_number=phone_number, message=message)
        
        if not success:
            raise Exception("SMS sending failed")
            
        logger.info(f"SMS task completed successfully for {phone_number}")
        return {"status": "success", "phone_number": phone_number}
        
    except Exception as exc:
        logger.error(f"SMS task failed: {exc}")
        if self.request.retries < self.max_retries:
            raise self.retry(countdown=60 * (2 ** self.request.retries), exc=exc)
        else:
            logger.error(f"SMS task failed permanently after {self.max_retries} retries")
            return {"status": "failed", "error": str(exc)}


@shared_task(bind=True, max_retries=2)
def bulk_notification_task(self, user_ids: List[str], title: str, message: str,
                          notification_type: str = Notification.NotificationType.INFO,
                          action_url: Optional[str] = None,
                          metadata: Optional[Dict[str, Any]] = None,
                          send_push: bool = False,
                          send_email: bool = False):
    """
    Asynchronous task to send bulk notifications
    """
    try:
        results = NotificationService.send_notification(
            user_ids=user_ids,
            title=title,
            message=message,
            notification_type=notification_type,
            action_url=action_url,
            metadata=metadata,
            send_push=send_push,
            send_email=send_email
        )
        
        logger.info(f"Bulk notification task completed: {results}")
        return {"status": "success", "results": results}
        
    except Exception as exc:
        logger.error(f"Bulk notification task failed: {exc}")
        if self.request.retries < self.max_retries:
            raise self.retry(countdown=120 * (2 ** self.request.retries), exc=exc)
        else:
            logger.error(f"Bulk notification task failed permanently after {self.max_retries} retries")
            return {"status": "failed", "error": str(exc)}


@shared_task
def send_welcome_notification_task(user_id: str):
    """
    Send welcome notification to new user
    """
    try:
        user = User.objects.get(id=user_id)
        
        # Create welcome notification
        NotificationService.create_notification(
            user=user,
            title="Welcome to Travelify!",
            message=f"Welcome {user.get_full_name() or user.username}! You've earned {user.loyalty_points} welcome points.",
            notification_type=Notification.NotificationType.SUCCESS,
            metadata={"welcome_points": user.loyalty_points}
        )
        
        # Send welcome email asynchronously
        send_template_email_task.delay(
            template_name='welcome_email',
            context={
                'user_name': user.get_full_name() or user.username,
                'email': user.email,
                'loyalty_points': user.loyalty_points,
            },
            recipient_list=[user.email]
        )
        
        logger.info(f"Welcome notification sent to user {user.username}")
        return {"status": "success", "user_id": user_id}
        
    except User.DoesNotExist:
        logger.error(f"User with ID {user_id} not found")
        return {"status": "failed", "error": "User not found"}
    except Exception as exc:
        logger.error(f"Welcome notification task failed: {exc}")
        return {"status": "failed", "error": str(exc)}


@shared_task
def send_booking_confirmation_task(user_id: str, booking_data: Dict[str, Any]):
    """
    Send booking confirmation notification
    """
    try:
        user = User.objects.get(id=user_id)
        
        # Create booking confirmation notification
        NotificationService.create_notification(
            user=user,
            title="Booking Confirmed!",
            message=f"Your booking #{booking_data.get('booking_number')} has been confirmed.",
            notification_type=Notification.NotificationType.BOOKING,
            metadata=booking_data
        )
        
        # Send confirmation email asynchronously
        send_template_email_task.delay(
            template_name='booking_confirmation',
            context={
                'user_name': user.get_full_name() or user.username,
                'booking_number': booking_data.get('booking_number'),
                'hotel_name': booking_data.get('hotel_name'),
                'check_in': booking_data.get('check_in_date'),
                'check_out': booking_data.get('check_out_date'),
                'total_amount': booking_data.get('total_amount'),
            },
            recipient_list=[user.email]
        )
        
        logger.info(f"Booking confirmation sent to user {user.username}")
        return {"status": "success", "user_id": user_id}
        
    except User.DoesNotExist:
        logger.error(f"User with ID {user_id} not found")
        return {"status": "failed", "error": "User not found"}
    except Exception as exc:
        logger.error(f"Booking confirmation task failed: {exc}")
        return {"status": "failed", "error": str(exc)}


@shared_task
def cleanup_old_notifications_task(days: int = 30):
    """
    Clean up old read notifications
    """
    try:
        from django.utils import timezone
        from datetime import timedelta
        
        cutoff_date = timezone.now() - timedelta(days=days)
        
        # Delete old read notifications
        deleted_count = Notification.objects.filter(
            is_read=True,
            read_at__lt=cutoff_date
        ).delete()[0]
        
        logger.info(f"Cleaned up {deleted_count} old notifications")
        return {"status": "success", "deleted_count": deleted_count}
        
    except Exception as exc:
        logger.error(f"Cleanup task failed: {exc}")
        return {"status": "failed", "error": str(exc)}
