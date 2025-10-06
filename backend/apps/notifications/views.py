"""
Notifications Views - API endpoints for notification management
"""
from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from core.utils.pagination import StandardResultsSetPagination
from core.utils.responses import success_response, error_response
from core.permissions import IsAdminUser, IsActiveUser
from .models import Notification, EmailTemplate, PushNotification, NotificationPreference
from .serializers import (
    NotificationSerializer, NotificationListSerializer, MarkAsReadSerializer,
    EmailTemplateSerializer, PushNotificationSerializer, NotificationPreferenceSerializer,
    SendNotificationSerializer
)
from .services import NotificationService
from .tasks import bulk_notification_task


class NotificationListView(generics.ListAPIView):
    """
    List user's notifications
    """
    serializer_class = NotificationListSerializer
    permission_classes = [permissions.IsAuthenticated, IsActiveUser]
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['notification_type', 'is_read']
    ordering_fields = ['created_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


class NotificationDetailView(generics.RetrieveUpdateAPIView):
    """
    Retrieve and update notification
    """
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated, IsActiveUser]
    
    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)
    
    def retrieve(self, request, *args, **kwargs):
        """Mark notification as read when retrieved"""
        instance = self.get_object()
        if not instance.is_read:
            instance.mark_as_read()
        
        serializer = self.get_serializer(instance)
        return success_response(data=serializer.data)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated, IsActiveUser])
def mark_notifications_as_read(request):
    """
    Mark multiple notifications as read
    """
    serializer = MarkAsReadSerializer(data=request.data)
    if serializer.is_valid():
        notification_ids = serializer.validated_data['notification_ids']
        count = NotificationService.mark_notifications_as_read(
            user=request.user,
            notification_ids=notification_ids
        )
        
        return success_response(
            data={'marked_as_read': count},
            message=f"{count} notifications marked as read"
        )
    
    return error_response(
        message="Invalid data",
        errors=serializer.errors,
        status_code=status.HTTP_400_BAD_REQUEST
    )


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated, IsActiveUser])
def mark_all_as_read(request):
    """
    Mark all user notifications as read
    """
    notifications = Notification.objects.filter(user=request.user, is_read=False)
    count = 0
    
    for notification in notifications:
        notification.mark_as_read()
        count += 1
    
    return success_response(
        data={'marked_as_read': count},
        message=f"All {count} notifications marked as read"
    )


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated, IsActiveUser])
def unread_count(request):
    """
    Get count of unread notifications
    """
    count = NotificationService.get_unread_count(request.user)
    return success_response(
        data={'unread_count': count},
        message="Unread count retrieved successfully"
    )


class NotificationPreferenceView(generics.RetrieveUpdateAPIView):
    """
    Get and update user notification preferences
    """
    serializer_class = NotificationPreferenceSerializer
    permission_classes = [permissions.IsAuthenticated, IsActiveUser]
    
    def get_object(self):
        preferences, created = NotificationPreference.objects.get_or_create(
            user=self.request.user
        )
        return preferences
    
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return success_response(
                data=serializer.data,
                message="Notification preferences updated successfully"
            )
        
        return error_response(
            message="Invalid data",
            errors=serializer.errors,
            status_code=status.HTTP_400_BAD_REQUEST
        )


# Admin Views

class EmailTemplateListCreateView(generics.ListCreateAPIView):
    """
    List and create email templates (Admin only)
    """
    queryset = EmailTemplate.objects.all()
    serializer_class = EmailTemplateSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['is_active']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class EmailTemplateDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update and delete email templates (Admin only)
    """
    queryset = EmailTemplate.objects.all()
    serializer_class = EmailTemplateSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]


class PushNotificationListView(generics.ListAPIView):
    """
    List push notifications (Admin only)
    """
    queryset = PushNotification.objects.all()
    serializer_class = PushNotificationSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['status', 'user']
    ordering_fields = ['created_at', 'sent_at']
    ordering = ['-created_at']


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated, IsAdminUser])
def send_bulk_notification(request):
    """
    Send notification to multiple users (Admin only)
    """
    serializer = SendNotificationSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        
        # Send notifications asynchronously
        task = bulk_notification_task.delay(
            user_ids=[str(uid) for uid in data['user_ids']],
            title=data['title'],
            message=data['message'],
            notification_type=data['notification_type'],
            action_url=data.get('action_url'),
            metadata=data.get('metadata', {}),
            send_push=data.get('send_push', False),
            send_email=data.get('send_email', False)
        )
        
        return success_response(
            data={'task_id': task.id},
            message="Bulk notification task started successfully"
        )
    
    return error_response(
        message="Invalid data",
        errors=serializer.errors,
        status_code=status.HTTP_400_BAD_REQUEST
    )


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated, IsAdminUser])
def notification_stats(request):
    """
    Get notification statistics (Admin only)
    """
    from django.db.models import Count, Q
    from datetime import datetime, timedelta
    
    # Get stats for last 30 days
    thirty_days_ago = datetime.now() - timedelta(days=30)
    
    stats = {
        'total_notifications': Notification.objects.count(),
        'unread_notifications': Notification.objects.filter(is_read=False).count(),
        'notifications_last_30_days': Notification.objects.filter(
            created_at__gte=thirty_days_ago
        ).count(),
        'notifications_by_type': list(
            Notification.objects.values('notification_type').annotate(
                count=Count('id')
            )
        ),
        'push_notifications': {
            'total': PushNotification.objects.count(),
            'sent': PushNotification.objects.filter(
                status=PushNotification.Status.SENT
            ).count(),
            'failed': PushNotification.objects.filter(
                status=PushNotification.Status.FAILED
            ).count(),
        },
        'email_templates': {
            'total': EmailTemplate.objects.count(),
            'active': EmailTemplate.objects.filter(is_active=True).count(),
        }
    }
    
    return success_response(
        data=stats,
        message="Notification statistics retrieved successfully"
    )