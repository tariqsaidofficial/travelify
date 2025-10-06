"""
Loyalty System URL Configuration
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for ViewSets
router = DefaultRouter()
router.register(r'tiers', views.LoyaltyTierViewSet, basename='loyaltytier')
router.register(r'rewards', views.RewardViewSet, basename='reward')
router.register(r'categories', views.RewardCategoryViewSet, basename='rewardcategory')
router.register(r'user-rewards', views.UserRewardViewSet, basename='userreward')
router.register(r'point-logs', views.LoyaltyPointLogViewSet, basename='loyaltypointlog')

urlpatterns = [
    # ViewSet URLs
    path('', include(router.urls)),
    
    # Points Management
    path('points/', views.UserPointsView.as_view(), name='user-points'),
    path('points/balance/', views.PointsBalanceView.as_view(), name='points-balance'),
    path('points/earn/', views.EarnPointsView.as_view(), name='earn-points'),
    path('points/spend/', views.SpendPointsView.as_view(), name='spend-points'),
    path('points/transfer/', views.TransferPointsView.as_view(), name='transfer-points'),
    path('points/history/', views.PointsHistoryView.as_view(), name='points-history'),
    
    # Rewards Management
    path('rewards/available/', views.AvailableRewardsView.as_view(), name='available-rewards'),
    path('rewards/redeem/', views.RedeemRewardView.as_view(), name='redeem-reward'),
    path('rewards/redeemed/', views.RedeemedRewardsView.as_view(), name='redeemed-rewards'),
    path('rewards/<uuid:reward_id>/details/', views.RewardDetailsView.as_view(), name='reward-details'),
    path('rewards/categories/<uuid:category_id>/', views.RewardsByCategoryView.as_view(), name='rewards-by-category'),
    
    # Tier Management
    path('tiers/current/', views.CurrentTierView.as_view(), name='current-tier'),
    path('tiers/progress/', views.TierProgressView.as_view(), name='tier-progress'),
    path('tiers/benefits/', views.TierBenefitsView.as_view(), name='tier-benefits'),
    path('tiers/upgrade/', views.UpgradeTierView.as_view(), name='upgrade-tier'),
    
    # Loyalty Analytics
    path('analytics/overview/', views.LoyaltyAnalyticsView.as_view(), name='loyalty-analytics'),
    path('analytics/engagement/', views.EngagementAnalyticsView.as_view(), name='engagement-analytics'),
    path('analytics/redemption/', views.RedemptionAnalyticsView.as_view(), name='redemption-analytics'),
    path('analytics/tier-distribution/', views.TierDistributionView.as_view(), name='tier-distribution'),
    
    # Referral System
    path('referrals/', views.ReferralSystemView.as_view(), name='referral-system'),
    path('referrals/code/', views.ReferralCodeView.as_view(), name='referral-code'),
    path('referrals/invite/', views.SendReferralView.as_view(), name='send-referral'),
    path('referrals/history/', views.ReferralHistoryView.as_view(), name='referral-history'),
    
    # Challenges and Missions
    path('challenges/', views.ChallengesView.as_view(), name='challenges'),
    path('challenges/active/', views.ActiveChallengesView.as_view(), name='active-challenges'),
    path('challenges/<uuid:challenge_id>/join/', views.JoinChallengeView.as_view(), name='join-challenge'),
    path('challenges/<uuid:challenge_id>/progress/', views.ChallengeProgressView.as_view(), name='challenge-progress'),
    
    # Leaderboard
    path('leaderboard/', views.LeaderboardView.as_view(), name='leaderboard'),
    path('leaderboard/monthly/', views.MonthlyLeaderboardView.as_view(), name='monthly-leaderboard'),
    path('leaderboard/friends/', views.FriendsLeaderboardView.as_view(), name='friends-leaderboard'),
    
    # Notifications
    path('notifications/points/', views.PointsNotificationsView.as_view(), name='points-notifications'),
    path('notifications/rewards/', views.RewardsNotificationsView.as_view(), name='rewards-notifications'),
    path('notifications/tier/', views.TierNotificationsView.as_view(), name='tier-notifications'),
    
    # Admin Tools
    path('admin/bulk-points/', views.BulkPointsView.as_view(), name='bulk-points'),
    path('admin/expire-points/', views.ExpirePointsView.as_view(), name='expire-points'),
    path('admin/reward-usage/', views.RewardUsageReportView.as_view(), name='reward-usage-report'),
    path('admin/loyalty-report/', views.LoyaltyReportView.as_view(), name='loyalty-report'),
]