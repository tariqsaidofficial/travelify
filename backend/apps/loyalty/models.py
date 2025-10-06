"""
Loyalty Models - Loyalty points and rewards system
"""
import uuid
from django.db import models
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model

User = get_user_model()


class LoyaltyPointLog(models.Model):
    """
    Track loyalty points earned and spent by users
    """
    class ActionType(models.TextChoices):
        EARNED_BOOKING = 'EARNED_BOOKING', _('Earned from Booking')
        EARNED_ORDER = 'EARNED_ORDER', _('Earned from Order')
        EARNED_REFERRAL = 'EARNED_REFERRAL', _('Earned from Referral')
        EARNED_REVIEW = 'EARNED_REVIEW', _('Earned from Review')
        EARNED_SIGNUP = 'EARNED_SIGNUP', _('Earned from Signup')
        EARNED_BONUS = 'EARNED_BONUS', _('Bonus Points')
        SPENT_BOOKING = 'SPENT_BOOKING', _('Spent on Booking')
        SPENT_ORDER = 'SPENT_ORDER', _('Spent on Order')
        SPENT_REWARD = 'SPENT_REWARD', _('Spent on Reward')
        EXPIRED = 'EXPIRED', _('Points Expired')
        ADJUSTED = 'ADJUSTED', _('Manual Adjustment')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # User information
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='loyalty_logs',
        help_text=_("User whose points were affected")
    )
    
    # Points information
    points = models.IntegerField(
        help_text=_("Points amount (positive for earned, negative for spent)")
    )
    
    action_type = models.CharField(
        max_length=20,
        choices=ActionType.choices,
        help_text=_("Type of action that generated points")
    )
    
    # Description and reference
    description = models.TextField(
        help_text=_("Description of the points transaction")
    )
    
    reference_id = models.CharField(
        max_length=100,
        blank=True,
        help_text=_("Reference ID (booking number, order number, etc.)")
    )
    
    # Balance tracking
    balance_before = models.PositiveIntegerField(
        help_text=_("User's points balance before this transaction")
    )
    
    balance_after = models.PositiveIntegerField(
        help_text=_("User's points balance after this transaction")
    )
    
    # Expiration
    expires_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("When these points expire (for earned points)")
    )
    
    # Admin information
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_loyalty_logs',
        help_text=_("Admin user who created this entry (for manual adjustments)")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'loyalty_point_logs'
        verbose_name = _('Loyalty Point Log')
        verbose_name_plural = _('Loyalty Point Logs')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['action_type']),
            models.Index(fields=['reference_id']),
            models.Index(fields=['created_at']),
            models.Index(fields=['expires_at']),
        ]
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.points} points ({self.action_type})"
    
    def is_earning(self):
        """Check if this is a points earning transaction"""
        return self.points > 0
    
    def is_spending(self):
        """Check if this is a points spending transaction"""
        return self.points < 0
    
    def is_expired(self):
        """Check if these points have expired"""
        if self.expires_at:
            from django.utils import timezone
            return timezone.now() > self.expires_at
        return False


class RewardCategory(models.Model):
    """
    Categories for loyalty rewards
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'reward_categories'
        verbose_name = _('Reward Category')
        verbose_name_plural = _('Reward Categories')
        ordering = ['sort_order', 'name']
    
    def __str__(self):
        return self.name


class Reward(models.Model):
    """
    Available loyalty rewards that users can redeem
    """
    class Type(models.TextChoices):
        DISCOUNT = 'DISCOUNT', _('Discount')
        FREE_ITEM = 'FREE_ITEM', _('Free Item')
        UPGRADE = 'UPGRADE', _('Upgrade')
        CASHBACK = 'CASHBACK', _('Cashback')
        GIFT_CARD = 'GIFT_CARD', _('Gift Card')
        EXPERIENCE = 'EXPERIENCE', _('Experience')
    
    class Status(models.TextChoices):
        ACTIVE = 'ACTIVE', _('Active')
        INACTIVE = 'INACTIVE', _('Inactive')
        EXPIRED = 'EXPIRED', _('Expired')
        OUT_OF_STOCK = 'OUT_OF_STOCK', _('Out of Stock')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Basic information
    name = models.CharField(max_length=200, help_text=_("Reward name"))
    description = models.TextField(help_text=_("Reward description"))
    short_description = models.CharField(
        max_length=300,
        blank=True,
        help_text=_("Short reward description")
    )
    
    # Category
    category = models.ForeignKey(
        RewardCategory,
        on_delete=models.CASCADE,
        related_name='rewards',
        help_text=_("Reward category")
    )
    
    # Type and value
    type = models.CharField(
        max_length=20,
        choices=Type.choices,
        help_text=_("Type of reward")
    )
    
    points_required = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        help_text=_("Points required to redeem this reward")
    )
    
    # Value (for discounts, cashback, etc.)
    value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text=_("Monetary value of the reward")
    )
    
    percentage_value = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text=_("Percentage value for discount rewards")
    )
    
    # Availability
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
        help_text=_("Reward status")
    )
    
    stock_quantity = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text=_("Available stock (null for unlimited)")
    )
    
    # Validity
    valid_from = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Reward valid from date")
    )
    
    valid_until = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Reward valid until date")
    )
    
    # Usage limits
    max_redemptions_per_user = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text=_("Maximum redemptions per user")
    )
    
    total_redemptions = models.PositiveIntegerField(
        default=0,
        help_text=_("Total number of redemptions")
    )
    
    # Media
    image = models.URLField(
        blank=True,
        help_text=_("Reward image URL")
    )
    
    # Terms and conditions
    terms_and_conditions = models.TextField(
        blank=True,
        help_text=_("Terms and conditions for this reward")
    )
    
    # Display settings
    is_featured = models.BooleanField(
        default=False,
        help_text=_("Featured reward")
    )
    
    sort_order = models.PositiveIntegerField(default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'rewards'
        verbose_name = _('Reward')
        verbose_name_plural = _('Rewards')
        ordering = ['sort_order', 'points_required']
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['status']),
            models.Index(fields=['points_required']),
            models.Index(fields=['is_featured']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.points_required} points)"
    
    def is_available(self):
        """Check if reward is available for redemption"""
        from django.utils import timezone
        now = timezone.now()
        
        # Check status
        if self.status != self.Status.ACTIVE:
            return False
        
        # Check validity dates
        if self.valid_from and now < self.valid_from:
            return False
        
        if self.valid_until and now > self.valid_until:
            return False
        
        # Check stock
        if self.stock_quantity is not None and self.stock_quantity <= 0:
            return False
        
        return True
    
    def can_redeem(self, user):
        """Check if user can redeem this reward"""
        if not self.is_available():
            return False
        
        # Check user's points balance
        if user.loyalty_points < self.points_required:
            return False
        
        # Check per-user redemption limit
        if self.max_redemptions_per_user:
            user_redemptions = self.user_rewards.filter(
                user=user,
                status=UserReward.Status.REDEEMED
            ).count()
            
            if user_redemptions >= self.max_redemptions_per_user:
                return False
        
        return True
    
    def redeem_for_user(self, user):
        """Redeem this reward for a user"""
        if not self.can_redeem(user):
            return None
        
        # Deduct points from user
        if not user.deduct_loyalty_points(self.points_required):
            return None
        
        # Create user reward
        user_reward = UserReward.objects.create(
            user=user,
            reward=self,
            points_spent=self.points_required,
            status=UserReward.Status.REDEEMED
        )
        
        # Update stock
        if self.stock_quantity is not None:
            self.stock_quantity -= 1
            self.save(update_fields=['stock_quantity'])
        
        # Update total redemptions
        self.total_redemptions += 1
        self.save(update_fields=['total_redemptions'])
        
        # Log the points transaction
        LoyaltyPointLog.objects.create(
            user=user,
            points=-self.points_required,
            action_type=LoyaltyPointLog.ActionType.SPENT_REWARD,
            description=f"Redeemed reward: {self.name}",
            reference_id=str(user_reward.id),
            balance_before=user.loyalty_points + self.points_required,
            balance_after=user.loyalty_points
        )
        
        return user_reward


class UserReward(models.Model):
    """
    Track rewards redeemed by users
    """
    class Status(models.TextChoices):
        REDEEMED = 'REDEEMED', _('Redeemed')
        USED = 'USED', _('Used')
        EXPIRED = 'EXPIRED', _('Expired')
        CANCELLED = 'CANCELLED', _('Cancelled')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Relationships
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='user_rewards',
        help_text=_("User who redeemed the reward")
    )
    
    reward = models.ForeignKey(
        Reward,
        on_delete=models.CASCADE,
        related_name='user_rewards',
        help_text=_("Reward that was redeemed")
    )
    
    # Redemption details
    points_spent = models.PositiveIntegerField(
        help_text=_("Points spent to redeem this reward")
    )
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.REDEEMED,
        help_text=_("Status of the redeemed reward")
    )
    
    # Usage tracking
    used_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("When the reward was used")
    )
    
    expires_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("When the reward expires")
    )
    
    # Reward snapshot (in case reward details change)
    reward_name = models.CharField(max_length=200)
    reward_description = models.TextField()
    reward_value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )
    
    # Usage details
    usage_reference = models.CharField(
        max_length=100,
        blank=True,
        help_text=_("Reference for where/how the reward was used")
    )
    
    usage_notes = models.TextField(
        blank=True,
        help_text=_("Notes about reward usage")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_rewards'
        verbose_name = _('User Reward')
        verbose_name_plural = _('User Rewards')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['reward']),
            models.Index(fields=['status']),
            models.Index(fields=['created_at']),
            models.Index(fields=['expires_at']),
        ]
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.reward_name}"
    
    def save(self, *args, **kwargs):
        """Save reward snapshot"""
        if not self.reward_name:
            self.reward_name = self.reward.name
            self.reward_description = self.reward.description
            self.reward_value = self.reward.value
        
        super().save(*args, **kwargs)
    
    def is_expired(self):
        """Check if reward has expired"""
        if self.expires_at:
            from django.utils import timezone
            return timezone.now() > self.expires_at
        return False
    
    def can_use(self):
        """Check if reward can be used"""
        return (self.status == self.Status.REDEEMED and 
                not self.is_expired())
    
    def mark_as_used(self, reference="", notes=""):
        """Mark reward as used"""
        if self.can_use():
            from django.utils import timezone
            self.status = self.Status.USED
            self.used_at = timezone.now()
            self.usage_reference = reference
            self.usage_notes = notes
            self.save(update_fields=['status', 'used_at', 'usage_reference', 'usage_notes'])
            return True
        return False


class LoyaltyTier(models.Model):
    """
    Loyalty program tiers based on points or activity
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Tier information
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    # Requirements
    min_points = models.PositiveIntegerField(
        help_text=_("Minimum points required for this tier")
    )
    
    min_bookings = models.PositiveIntegerField(
        default=0,
        help_text=_("Minimum bookings required for this tier")
    )
    
    # Benefits
    points_multiplier = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=1.00,
        help_text=_("Points earning multiplier for this tier")
    )
    
    discount_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.00,
        help_text=_("Discount percentage for this tier")
    )
    
    # Display
    color = models.CharField(max_length=7, blank=True)  # Hex color
    icon = models.CharField(max_length=50, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'loyalty_tiers'
        verbose_name = _('Loyalty Tier')
        verbose_name_plural = _('Loyalty Tiers')
        ordering = ['sort_order', 'min_points']
    
    def __str__(self):
        return self.name
    
    @classmethod
    def get_user_tier(cls, user):
        """Get the appropriate tier for a user"""
        user_bookings = user.bookings.filter(
            status='COMPLETED'
        ).count()
        
        return cls.objects.filter(
            is_active=True,
            min_points__lte=user.loyalty_points,
            min_bookings__lte=user_bookings
        ).order_by('-min_points').first()
