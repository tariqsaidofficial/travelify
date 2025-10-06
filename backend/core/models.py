"""
Core Base Models - Abstract base models for common functionality
"""
import uuid
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class BaseModel(models.Model):
    """
    Abstract base model with UUID primary key and timestamps
    """
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        help_text=_("Unique identifier")
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text=_("Date and time when the record was created")
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text=_("Date and time when the record was last updated")
    )
    
    class Meta:
        abstract = True
        ordering = ['-created_at']


class TimeStampedModel(models.Model):
    """
    Abstract model with timestamp fields
    """
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text=_("Date and time when the record was created")
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text=_("Date and time when the record was last updated")
    )
    
    class Meta:
        abstract = True
        ordering = ['-created_at']


class SoftDeleteManager(models.Manager):
    """
    Manager for soft delete functionality
    """
    def get_queryset(self):
        """Return only non-deleted objects"""
        return super().get_queryset().filter(is_deleted=False)
    
    def deleted(self):
        """Return only deleted objects"""
        return super().get_queryset().filter(is_deleted=True)
    
    def with_deleted(self):
        """Return all objects including deleted ones"""
        return super().get_queryset()


class SoftDeleteModel(BaseModel):
    """
    Abstract model with soft delete functionality
    """
    is_deleted = models.BooleanField(
        default=False,
        help_text=_("Whether the record is soft deleted")
    )
    
    deleted_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Date and time when the record was soft deleted")
    )
    
    deleted_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='%(class)s_deleted_records',
        help_text=_("User who soft deleted this record")
    )
    
    # Managers
    objects = SoftDeleteManager()
    all_objects = models.Manager()  # Access to all objects including deleted
    
    class Meta:
        abstract = True
    
    def delete(self, using=None, keep_parents=False, user=None):
        """
        Soft delete the object
        """
        self.is_deleted = True
        self.deleted_at = timezone.now()
        if user:
            self.deleted_by = user
        self.save(using=using, update_fields=['is_deleted', 'deleted_at', 'deleted_by'])
    
    def hard_delete(self, using=None, keep_parents=False):
        """
        Permanently delete the object
        """
        super().delete(using=using, keep_parents=keep_parents)
    
    def restore(self):
        """
        Restore a soft deleted object
        """
        self.is_deleted = False
        self.deleted_at = None
        self.deleted_by = None
        self.save(update_fields=['is_deleted', 'deleted_at', 'deleted_by'])


class PublishableModel(BaseModel):
    """
    Abstract model for publishable content
    """
    class Status(models.TextChoices):
        DRAFT = 'DRAFT', _('Draft')
        PUBLISHED = 'PUBLISHED', _('Published')
        ARCHIVED = 'ARCHIVED', _('Archived')
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        help_text=_("Publication status")
    )
    
    published_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Date and time when the content was published")
    )
    
    class Meta:
        abstract = True
    
    def publish(self):
        """Publish the content"""
        self.status = self.Status.PUBLISHED
        self.published_at = timezone.now()
        self.save(update_fields=['status', 'published_at'])
    
    def unpublish(self):
        """Unpublish the content"""
        self.status = self.Status.DRAFT
        self.published_at = None
        self.save(update_fields=['status', 'published_at'])
    
    def archive(self):
        """Archive the content"""
        self.status = self.Status.ARCHIVED
        self.save(update_fields=['status'])
    
    @property
    def is_published(self):
        """Check if content is published"""
        return self.status == self.Status.PUBLISHED
