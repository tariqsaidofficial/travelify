"""
Loyalty Serializers - API serialization for loyalty models
"""
from rest_framework import serializers
from decimal import Decimal
from django.utils.translation import gettext_lazy as _
from django.db import models
from .models import LoyaltyTier, RewardCategory, Reward, LoyaltyPointLog, UserReward


class LoyaltyTierSerializer(serializers.ModelSerializer):
    """Serializer for LoyaltyTier model"""
    users_count = serializers.SerializerMethodField()
    
    class Meta:
        model = LoyaltyTier
        fields = [
            'id', 'name', 'min_points', 'description', 'benefits',
            'is_active', 'users_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_users_count(self, obj):
        """Get count of users in this tier"""
        return obj.users.count()
    
    def validate_min_points(self, value):
        """Validate minimum points is non-negative"""
        if value < 0:
            raise serializers.ValidationError(_("Minimum points cannot be negative"))
        return value


class RewardCategorySerializer(serializers.ModelSerializer):
    """Serializer for RewardCategory model"""
    rewards_count = serializers.SerializerMethodField()
    
    class Meta:
        model = RewardCategory
        fields = [
            'id', 'name', 'description', 'icon', 'is_active',
            'rewards_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_rewards_count(self, obj):
        """Get count of active rewards in this category"""
        return obj.rewards.filter(status='ACTIVE').count()


class RewardSerializer(serializers.ModelSerializer):
    """Serializer for Reward model"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    type_display = serializers.CharField(source='get_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    redemptions_count = serializers.SerializerMethodField()
    is_available = serializers.SerializerMethodField()
    
    class Meta:
        model = Reward
        fields = [
            'id', 'name', 'description', 'category', 'category_name',
            'type', 'type_display', 'points_required', 'value',
            'status', 'status_display', 'valid_from', 'valid_until',
            'max_redemptions_per_user', 'redemptions_count', 'is_available',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_redemptions_count(self, obj):
        """Get total redemptions count"""
        return obj.user_rewards.filter(status='REDEEMED').count()
    
    def get_is_available(self, obj):
        """Check if reward is currently available"""
        from django.utils import timezone
        now = timezone.now()
        
        # Check status
        if obj.status != 'ACTIVE':
            return False
        
        # Check validity period
        if obj.valid_from and now < obj.valid_from:
            return False
        
        if obj.valid_until and now > obj.valid_until:
            return False
        
        return True
    
    def validate_points_required(self, value):
        """Validate points required is positive"""
        if value <= 0:
            raise serializers.ValidationError(_("Points required must be positive"))
        return value
    
    def validate_value(self, value):
        """Validate reward value"""
        if value is not None and value <= 0:
            raise serializers.ValidationError(_("Reward value must be positive"))
        return value
    
    def validate(self, data):
        """Validate reward data"""
        valid_from = data.get('valid_from')
        valid_until = data.get('valid_until')
        
        if valid_from and valid_until and valid_from >= valid_until:
            raise serializers.ValidationError(_("Valid from date must be before valid until date"))
        
        return data


class LoyaltyPointLogSerializer(serializers.ModelSerializer):
    """Serializer for LoyaltyPointLog model"""
    user_email = serializers.CharField(source='user.email', read_only=True)
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    action_type_display = serializers.CharField(source='get_action_type_display', read_only=True)
    
    class Meta:
        model = LoyaltyPointLog
        fields = [
            'id', 'user', 'user_email', 'user_name', 'points',
            'action_type', 'action_type_display', 'description',
            'reference_id', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
    
    def validate_points(self, value):
        """Validate points value"""
        if value == 0:
            raise serializers.ValidationError(_("Points value cannot be zero"))
        return value


class UserRewardSerializer(serializers.ModelSerializer):
    """Serializer for UserReward model"""
    user_email = serializers.CharField(source='user.email', read_only=True)
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    reward_name = serializers.CharField(source='reward.name', read_only=True)
    reward_description = serializers.CharField(source='reward.description', read_only=True)
    reward_points = serializers.IntegerField(source='reward.points_required', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = UserReward
        fields = [
            'id', 'user', 'user_email', 'user_name', 'reward', 'reward_name',
            'reward_description', 'reward_points', 'status', 'status_display',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class UserPointsSerializer(serializers.Serializer):
    """Serializer for user points information"""
    total_points = serializers.IntegerField()
    current_tier = LoyaltyTierSerializer(read_only=True)
    next_tier = LoyaltyTierSerializer(read_only=True)
    points_to_next_tier = serializers.IntegerField()
    lifetime_points = serializers.IntegerField()
    points_this_month = serializers.IntegerField()
    recent_activities = LoyaltyPointLogSerializer(many=True, read_only=True)


class RedeemRewardSerializer(serializers.Serializer):
    """Serializer for reward redemption"""
    reward_id = serializers.UUIDField()
    
    def validate_reward_id(self, value):
        """Validate reward exists and is available"""
        try:
            reward = Reward.objects.get(id=value)
            
            # Check if reward is active
            if reward.status != 'ACTIVE':
                raise serializers.ValidationError(_("Reward is not active"))
            
            # Check validity period
            from django.utils import timezone
            now = timezone.now()
            
            if reward.valid_from and now < reward.valid_from:
                raise serializers.ValidationError(_("Reward is not yet available"))
            
            if reward.valid_until and now > reward.valid_until:
                raise serializers.ValidationError(_("Reward has expired"))
            
            return value
            
        except Reward.DoesNotExist:
            raise serializers.ValidationError(_("Reward not found"))
    
    def validate(self, data):
        """Validate redemption request"""
        user = self.context.get('request').user if self.context.get('request') else None
        reward_id = data.get('reward_id')
        
        if user and reward_id:
            try:
                reward = Reward.objects.get(id=reward_id)
                
                # Check if user has enough points
                if user.loyalty_points < reward.points_required:
                    raise serializers.ValidationError(
                        _("Insufficient points. Required: {}, Available: {}").format(
                            reward.points_required, user.loyalty_points
                        )
                    )
                
                # Check per-user redemption limit
                if reward.max_redemptions_per_user:
                    user_redemptions = UserReward.objects.filter(
                        user=user, reward=reward, status='REDEEMED'
                    ).count()
                    
                    if user_redemptions >= reward.max_redemptions_per_user:
                        raise serializers.ValidationError(
                            _("Maximum redemptions per user exceeded")
                        )
                
            except Reward.DoesNotExist:
                pass  # Already handled in validate_reward_id
        
        return data


class EarnPointsSerializer(serializers.Serializer):
    """Serializer for earning points"""
    points = serializers.IntegerField(min_value=1)
    action_type = serializers.ChoiceField(choices=LoyaltyPointLog.ActionType.choices)
    description = serializers.CharField(max_length=255)
    reference_id = serializers.CharField(max_length=100, required=False, allow_blank=True)
    
    def validate_points(self, value):
        """Validate points is positive"""
        if value <= 0:
            raise serializers.ValidationError(_("Points must be positive"))
        return value


class SpendPointsSerializer(serializers.Serializer):
    """Serializer for spending points"""
    points = serializers.IntegerField(min_value=1)
    action_type = serializers.ChoiceField(choices=LoyaltyPointLog.ActionType.choices)
    description = serializers.CharField(max_length=255)
    reference_id = serializers.CharField(max_length=100, required=False, allow_blank=True)
    
    def validate_points(self, value):
        """Validate points is positive"""
        if value <= 0:
            raise serializers.ValidationError(_("Points must be positive"))
        return value
    
    def validate(self, data):
        """Validate user has enough points"""
        user = self.context.get('request').user if self.context.get('request') else None
        points = data.get('points')
        
        if user and points:
            if user.loyalty_points < points:
                raise serializers.ValidationError(
                    _("Insufficient points. Available: {}, Required: {}").format(
                        user.loyalty_points, points
                    )
                )
        
        return data


class TransferPointsSerializer(serializers.Serializer):
    """Serializer for transferring points between users"""
    recipient_email = serializers.EmailField()
    points = serializers.IntegerField(min_value=1)
    message = serializers.CharField(max_length=255, required=False, allow_blank=True)
    
    def validate_recipient_email(self, value):
        """Validate recipient exists"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        try:
            recipient = User.objects.get(email=value, is_active=True)
            return value
        except User.DoesNotExist:
            raise serializers.ValidationError(_("Recipient user not found"))
    
    def validate_points(self, value):
        """Validate points is positive"""
        if value <= 0:
            raise serializers.ValidationError(_("Points must be positive"))
        return value
    
    def validate(self, data):
        """Validate transfer request"""
        user = self.context.get('request').user if self.context.get('request') else None
        recipient_email = data.get('recipient_email')
        points = data.get('points')
        
        if user and recipient_email and points:
            # Check sender has enough points
            if user.loyalty_points < points:
                raise serializers.ValidationError(
                    _("Insufficient points. Available: {}, Required: {}").format(
                        user.loyalty_points, points
                    )
                )
            
            # Check not transferring to self
            if user.email == recipient_email:
                raise serializers.ValidationError(_("Cannot transfer points to yourself"))
        
        return data


class LoyaltyAnalyticsSerializer(serializers.Serializer):
    """Serializer for loyalty analytics data"""
    total_users = serializers.IntegerField()
    active_users = serializers.IntegerField()
    total_points_issued = serializers.IntegerField()
    total_points_redeemed = serializers.IntegerField()
    total_rewards_redeemed = serializers.IntegerField()
    average_points_per_user = serializers.FloatField()
    tier_distribution = serializers.DictField()
    top_rewards = serializers.ListField()
    monthly_activity = serializers.ListField()
    engagement_metrics = serializers.DictField()


class UserLoyaltyStatsSerializer(serializers.Serializer):
    """Serializer for individual user loyalty statistics"""
    user_id = serializers.UUIDField()
    total_points = serializers.IntegerField()
    lifetime_points = serializers.IntegerField()
    points_redeemed = serializers.IntegerField()
    current_tier = LoyaltyTierSerializer(read_only=True)
    rewards_redeemed_count = serializers.IntegerField()
    last_activity_date = serializers.DateTimeField()
    member_since = serializers.DateTimeField()
    monthly_points = serializers.ListField()


class RewardRecommendationSerializer(serializers.Serializer):
    """Serializer for reward recommendations"""
    reward = RewardSerializer(read_only=True)
    recommendation_score = serializers.FloatField()
    reason = serializers.CharField()
    user_can_afford = serializers.BooleanField()
    points_needed = serializers.IntegerField()


class LoyaltyTierProgressSerializer(serializers.Serializer):
    """Serializer for tier progress information"""
    current_tier = LoyaltyTierSerializer(read_only=True)
    next_tier = LoyaltyTierSerializer(read_only=True)
    current_points = serializers.IntegerField()
    points_to_next_tier = serializers.IntegerField()
    progress_percentage = serializers.FloatField()
    benefits_unlocked = serializers.ListField()
    benefits_to_unlock = serializers.ListField()


class BulkPointsSerializer(serializers.Serializer):
    """Serializer for bulk points operations"""
    user_emails = serializers.ListField(
        child=serializers.EmailField(),
        min_length=1,
        max_length=1000
    )
    points = serializers.IntegerField()
    action_type = serializers.ChoiceField(choices=LoyaltyPointLog.ActionType.choices)
    description = serializers.CharField(max_length=255)
    
    def validate_points(self, value):
        """Validate points value"""
        if value == 0:
            raise serializers.ValidationError(_("Points value cannot be zero"))
        return value
    
    def validate_user_emails(self, value):
        """Validate all user emails exist"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        existing_emails = set(
            User.objects.filter(
                email__in=value, is_active=True
            ).values_list('email', flat=True)
        )
        
        invalid_emails = set(value) - existing_emails
        if invalid_emails:
            raise serializers.ValidationError(
                _("Invalid user emails: {}").format(', '.join(invalid_emails))
            )
        
        return value


class LeaderboardSerializer(serializers.Serializer):
    """Serializer for leaderboard data"""
    rank = serializers.IntegerField()
    user_id = serializers.UUIDField()
    user_name = serializers.CharField()
    user_email = serializers.CharField()
    points = serializers.IntegerField()
    tier_name = serializers.CharField()
    change_from_last_period = serializers.IntegerField()


class PointsHistorySerializer(serializers.Serializer):
    """Serializer for points history with aggregation"""
    date = serializers.DateField()
    points_earned = serializers.IntegerField()
    points_spent = serializers.IntegerField()
    net_points = serializers.IntegerField()
    running_total = serializers.IntegerField()
    activities = LoyaltyPointLogSerializer(many=True, read_only=True)