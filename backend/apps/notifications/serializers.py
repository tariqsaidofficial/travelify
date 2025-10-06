"""
Notifications Serializers - API serialization for notification models
"""
from rest_framework import serializers
from .models import Notification, EmailTemplate, PushNotification, NotificationPreference


class NotificationSerializer(serializers.ModelSerializer):
    """
    Serializer for Notification model
    """
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Notification
        fields = [
            'id', 'user', 'title', 'message', 'notification_type',
            'is_read', 'read_at', 'action_url', 'metadata',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at', 'read_at']
    
    def create(self, validated_data):
        """Create notification with current user"""
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class NotificationListSerializer(serializers.ModelSerializer):
    """
    Simplified serializer for notification lists
    """
    class Meta:
        model = Notification
        fields = [
            'id', 'title', 'message', 'notification_type',
            'is_read', 'created_at'
        ]


class MarkAsReadSerializer(serializers.Serializer):
    """
    Serializer for marking notifications as read
    """
    notification_ids = serializers.ListField(
        child=serializers.UUIDField(),
        help_text="List of notification IDs to mark as read"
    )


class EmailTemplateSerializer(serializers.ModelSerializer):
    """
    Serializer for EmailTemplate model
    """
    class Meta:
        model = EmailTemplate
        fields = [
            'id', 'name', 'subject', 'html_content', 'text_content',
            'variables', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class PushNotificationSerializer(serializers.ModelSerializer):
    """
    Serializer for PushNotification model
    """
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = PushNotification
        fields = [
            'id', 'user', 'title', 'body', 'status', 'device_token',
            'sent_at', 'delivered_at', 'error_message', 'data',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'user', 'status', 'sent_at', 'delivered_at',
            'error_message', 'created_at', 'updated_at'
        ]


class NotificationPreferenceSerializer(serializers.ModelSerializer):
    """
    Serializer for NotificationPreference model
    """
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = NotificationPreference
        fields = [
            'id', 'user', 'email_notifications', 'push_notifications',
            'sms_notifications', 'booking_notifications', 'payment_notifications',
            'promotion_notifications', 'system_notifications',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']
    
    def update(self, instance, validated_data):
        """Update notification preferences"""
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class SendNotificationSerializer(serializers.Serializer):
    """
    Serializer for sending notifications
    """
    user_ids = serializers.ListField(
        child=serializers.UUIDField(),
        required=False,
        help_text="List of user IDs to send notification to"
    )
    title = serializers.CharField(max_length=200)
    message = serializers.CharField()
    notification_type = serializers.ChoiceField(
        choices=Notification.NotificationType.choices,
        default=Notification.NotificationType.INFO
    )
    action_url = serializers.URLField(required=False)
    metadata = serializers.JSONField(required=False, default=dict)
    send_push = serializers.BooleanField(default=False)
    send_email = serializers.BooleanField(default=False)
    
    def validate(self, data):
        """Validate notification data"""
        if not data.get('user_ids'):
            raise serializers.ValidationError("At least one user ID is required")
        return data