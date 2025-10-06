"""
Notifications Services - Email, Push, and SMS notification services
"""
import logging
from typing import List, Dict, Any, Optional
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.contrib.auth import get_user_model
from .models import Notification, EmailTemplate, PushNotification, NotificationPreference

User = get_user_model()
logger = logging.getLogger(__name__)


class EmailService:
    """
    Service for sending email notifications
    """
    
    @staticmethod
    def send_email(
        subject: str,
        message: str,
        recipient_list: List[str],
        from_email: Optional[str] = None,
        html_message: Optional[str] = None
    ) -> bool:
        """
        Send a simple email
        """
        try:
            from_email = from_email or settings.DEFAULT_FROM_EMAIL
            
            send_mail(
                subject=subject,
                message=message,
                from_email=from_email,
                recipient_list=recipient_list,
                html_message=html_message,
                fail_silently=False
            )
            logger.info(f"Email sent successfully to {len(recipient_list)} recipients")
            return True
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            return False
    
    @staticmethod
    def send_template_email(
        template_name: str,
        context: Dict[str, Any],
        recipient_list: List[str],
        from_email: Optional[str] = None
    ) -> bool:
        """
        Send email using a template
        """
        try:
            template = EmailTemplate.objects.get(name=template_name, is_active=True)
            
            # Render subject and content with context
            subject = template.subject.format(**context)
            html_content = template.html_content.format(**context)
            text_content = template.text_content.format(**context) if template.text_content else None
            
            from_email = from_email or settings.DEFAULT_FROM_EMAIL
            
            # Create email message
            email = EmailMultiAlternatives(
                subject=subject,
                body=text_content or html_content,
                from_email=from_email,
                to=recipient_list
            )
            
            if html_content:
                email.attach_alternative(html_content, "text/html")
            
            email.send()
            logger.info(f"Template email '{template_name}' sent to {len(recipient_list)} recipients")
            return True
            
        except EmailTemplate.DoesNotExist:
            logger.error(f"Email template '{template_name}' not found")
            return False
        except Exception as e:
            logger.error(f"Failed to send template email: {e}")
            return False
    
    @staticmethod
    def send_welcome_email(user: User) -> bool:
        """
        Send welcome email to new user
        """
        context = {
            'user_name': user.get_full_name() or user.username,
            'email': user.email,
            'loyalty_points': user.loyalty_points,
        }
        
        return EmailService.send_template_email(
            template_name='welcome_email',
            context=context,
            recipient_list=[user.email]
        )
    
    @staticmethod
    def send_booking_confirmation_email(user: User, booking_data: Dict[str, Any]) -> bool:
        """
        Send booking confirmation email
        """
        context = {
            'user_name': user.get_full_name() or user.username,
            'booking_number': booking_data.get('booking_number'),
            'hotel_name': booking_data.get('hotel_name'),
            'check_in': booking_data.get('check_in_date'),
            'check_out': booking_data.get('check_out_date'),
            'total_amount': booking_data.get('total_amount'),
        }
        
        return EmailService.send_template_email(
            template_name='booking_confirmation',
            context=context,
            recipient_list=[user.email]
        )


class PushNotificationService:
    """
    Service for sending push notifications
    """
    
    @staticmethod
    def send_push_notification(
        user: User,
        title: str,
        body: str,
        data: Optional[Dict[str, Any]] = None,
        device_token: Optional[str] = None
    ) -> bool:
        """
        Send push notification to user
        """
        try:
            # Create push notification record
            push_notification = PushNotification.objects.create(
                user=user,
                title=title,
                body=body,
                device_token=device_token or '',
                data=data or {}
            )
            
            # Here you would integrate with Firebase FCM or similar service
            # For now, we'll just log and mark as sent
            logger.info(f"Push notification sent to user {user.username}: {title}")
            
            push_notification.status = PushNotification.Status.SENT
            push_notification.save()
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to send push notification: {e}")
            return False
    
    @staticmethod
    def send_bulk_push_notification(
        user_ids: List[str],
        title: str,
        body: str,
        data: Optional[Dict[str, Any]] = None
    ) -> int:
        """
        Send push notification to multiple users
        """
        sent_count = 0
        users = User.objects.filter(id__in=user_ids)
        
        for user in users:
            if PushNotificationService.send_push_notification(user, title, body, data):
                sent_count += 1
        
        logger.info(f"Bulk push notification sent to {sent_count}/{len(users)} users")
        return sent_count


class NotificationService:
    """
    Main notification service that coordinates all notification types
    """
    
    @staticmethod
    def create_notification(
        user: User,
        title: str,
        message: str,
        notification_type: str = Notification.NotificationType.INFO,
        action_url: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Notification:
        """
        Create a new notification
        """
        return Notification.objects.create(
            user=user,
            title=title,
            message=message,
            notification_type=notification_type,
            action_url=action_url,
            metadata=metadata or {}
        )
    
    @staticmethod
    def send_notification(
        user_ids: List[str],
        title: str,
        message: str,
        notification_type: str = Notification.NotificationType.INFO,
        action_url: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
        send_push: bool = False,
        send_email: bool = False
    ) -> Dict[str, int]:
        """
        Send notification to multiple users
        """
        users = User.objects.filter(id__in=user_ids)
        results = {
            'notifications_created': 0,
            'push_notifications_sent': 0,
            'emails_sent': 0
        }
        
        for user in users:
            # Check user preferences
            try:
                preferences = user.notification_preferences
            except NotificationPreference.DoesNotExist:
                # Create default preferences
                preferences = NotificationPreference.objects.create(user=user)
            
            # Create in-app notification
            NotificationService.create_notification(
                user=user,
                title=title,
                message=message,
                notification_type=notification_type,
                action_url=action_url,
                metadata=metadata
            )
            results['notifications_created'] += 1
            
            # Send push notification if enabled
            if send_push and preferences.push_notifications:
                if PushNotificationService.send_push_notification(user, title, message):
                    results['push_notifications_sent'] += 1
            
            # Send email notification if enabled
            if send_email and preferences.email_notifications:
                if EmailService.send_email(
                    subject=title,
                    message=message,
                    recipient_list=[user.email]
                ):
                    results['emails_sent'] += 1
        
        return results
    
    @staticmethod
    def mark_notifications_as_read(user: User, notification_ids: List[str]) -> int:
        """
        Mark multiple notifications as read
        """
        notifications = Notification.objects.filter(
            user=user,
            id__in=notification_ids,
            is_read=False
        )
        
        count = 0
        for notification in notifications:
            notification.mark_as_read()
            count += 1
        
        return count
    
    @staticmethod
    def get_unread_count(user: User) -> int:
        """
        Get count of unread notifications for user
        """
        return Notification.objects.filter(user=user, is_read=False).count()


class SMSService:
    """
    Service for sending SMS notifications (placeholder for future implementation)
    """
    
    @staticmethod
    def send_sms(phone_number: str, message: str) -> bool:
        """
        Send SMS notification (to be implemented with SMS provider)
        """
        # Placeholder for SMS service integration
        logger.info(f"SMS would be sent to {phone_number}: {message}")
        return True
