"""
Notifications URLs - URL patterns for notification endpoints
"""
from django.urls import path
from . import views

app_name = 'notifications'

urlpatterns = [
    # User notification endpoints
    path('', views.NotificationListView.as_view(), name='notification-list'),
    path('<uuid:pk>/', views.NotificationDetailView.as_view(), name='notification-detail'),
    path('mark-as-read/', views.mark_notifications_as_read, name='mark-as-read'),
    path('mark-all-as-read/', views.mark_all_as_read, name='mark-all-as-read'),
    path('unread-count/', views.unread_count, name='unread-count'),
    path('preferences/', views.NotificationPreferenceView.as_view(), name='preferences'),
    
    # Admin endpoints
    path('admin/templates/', views.EmailTemplateListCreateView.as_view(), name='admin-templates'),
    path('admin/templates/<uuid:pk>/', views.EmailTemplateDetailView.as_view(), name='admin-template-detail'),
    path('admin/push-notifications/', views.PushNotificationListView.as_view(), name='admin-push-notifications'),
    path('admin/send-bulk/', views.send_bulk_notification, name='admin-send-bulk'),
    path('admin/stats/', views.notification_stats, name='admin-stats'),
]