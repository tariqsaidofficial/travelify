"""
Accounts Signals - Django signals for user-related events
"""
import logging
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in, user_login_failed
from django.contrib.auth import get_user_model
from .models import UserProfile

logger = logging.getLogger(__name__)
User = get_user_model()


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Create user profile when a new user is created
    """
    if created:
        try:
            # Create user profile
            UserProfile.objects.create(user=instance)
            logger.info(f"Created profile for user: {instance.email}")
            
            # Initialize loyalty points for new users (welcome bonus)
            if instance.loyalty_points == 0:
                instance.add_loyalty_points(100)  # Welcome bonus
                logger.info(f"Added welcome bonus points to user: {instance.email}")
            
        except Exception as e:
            logger.error(f"Error creating profile for user {instance.email}: {str(e)}")


@receiver(post_save, sender=User)
def user_post_save_handler(sender, instance, created, **kwargs):
    """
    Handle post-save actions for user
    """
    if created:
        try:
            # Send welcome notification (async)
            from apps.notifications.tasks import send_welcome_notification_task
            send_welcome_notification_task.delay(instance.id)
            logger.info(f"Queued welcome notification for user: {instance.email}")
            
        except Exception as e:
            logger.error(f"Error sending welcome notification to {instance.email}: {str(e)}")


@receiver(pre_save, sender=User)
def user_pre_save_handler(sender, instance, **kwargs):
    """
    Handle pre-save actions for user
    """
    try:
        # Check if email has changed
        if instance.pk:
            old_instance = User.objects.get(pk=instance.pk)
            if old_instance.email != instance.email:
                # Email changed, mark as unverified
                instance.is_verified = False
                logger.info(f"Email changed for user {instance.pk}, marked as unverified")
                
    except User.DoesNotExist:
        # New user, nothing to check
        pass
    except Exception as e:
        logger.error(f"Error in user pre-save handler: {str(e)}")


@receiver(user_logged_in)
def user_logged_in_handler(sender, request, user, **kwargs):
    """
    Handle user login events
    """
    try:
        # Log login activity
        logger.info(f"User logged in: {user.email} from IP: {request.META.get('REMOTE_ADDR', 'Unknown')}")
        
        # Update user's last login (Django handles this automatically, but we can add custom logic)
        # Add any custom login logic here
        
    except Exception as e:
        logger.error(f"Error in user login handler: {str(e)}")


@receiver(user_login_failed)
def user_login_failed_handler(sender, credentials, request, **kwargs):
    """
    Handle failed login attempts
    """
    try:
        # Log failed login attempt
        email = credentials.get('email', 'Unknown')
        ip_address = request.META.get('REMOTE_ADDR', 'Unknown')
        logger.warning(f"Failed login attempt for email: {email} from IP: {ip_address}")
        
        # Add any security measures here (rate limiting, account locking, etc.)
        
    except Exception as e:
        logger.error(f"Error in login failed handler: {str(e)}")


# Custom signal handlers for specific events
def send_email_verification_signal(user):
    """
    Send email verification signal
    """
    try:
        from apps.notifications.tasks import send_email_task
        from .models import EmailVerificationToken
        
        # Create verification token
        verification_token = EmailVerificationToken.create_for_user(user)
        
        # Send verification email (async)
        send_email_task.delay(
            recipient_email=user.email,
            subject="Verify your email address",
            template_name="email_verification",
            context={
                'user': user,
                'verification_token': verification_token.token,
                'verification_url': f"/verify-email/{verification_token.token}"
            }
        )
        logger.info(f"Queued email verification for user: {user.email}")
        
    except Exception as e:
        logger.error(f"Error sending email verification to {user.email}: {str(e)}")


def send_password_reset_signal(user, reset_token):
    """
    Send password reset signal
    """
    try:
        from apps.notifications.tasks import send_email_task
        
        # Send password reset email (async)
        send_email_task.delay(
            recipient_email=user.email,
            subject="Reset your password",
            template_name="password_reset",
            context={
                'user': user,
                'reset_token': reset_token.token,
                'reset_url': f"/reset-password/{reset_token.token}"
            }
        )
        logger.info(f"Queued password reset email for user: {user.email}")
        
    except Exception as e:
        logger.error(f"Error sending password reset email to {user.email}: {str(e)}")


def user_verified_signal(user):
    """
    Handle user email verification
    """
    try:
        # Send welcome email after verification
        from apps.notifications.tasks import send_email_task
        
        send_email_task.delay(
            recipient_email=user.email,
            subject="Welcome to Travelify!",
            template_name="welcome",
            context={'user': user}
        )
        logger.info(f"Queued welcome email for verified user: {user.email}")
        
    except Exception as e:
        logger.error(f"Error sending welcome email to {user.email}: {str(e)}")
