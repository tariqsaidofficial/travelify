"""
Accounts Views - User authentication and profile management APIs
"""
from django.contrib.auth import login, logout
from django.utils.translation import gettext_lazy as _
from rest_framework import status, permissions, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView as BaseTokenRefreshView
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
from drf_spectacular.utils import extend_schema, OpenApiResponse
from .models import User, UserProfile, PasswordResetToken, EmailVerificationToken
from .serializers import (
    UserSerializer, UserRegistrationSerializer, UserLoginSerializer,
    UserProfileUpdateSerializer, PasswordChangeSerializer,
    PasswordResetRequestSerializer, PasswordResetConfirmSerializer,
    EmailVerificationSerializer
)


class UserRegistrationView(APIView):
    """
    User registration endpoint
    """
    permission_classes = [permissions.AllowAny]
    
    @extend_schema(
        request=UserRegistrationSerializer,
        responses={
            201: OpenApiResponse(description="User registered successfully"),
            400: OpenApiResponse(description="Validation errors"),
        },
        description="Register a new user account"
    )
    def post(self, request):
        """Register a new user"""
        serializer = UserRegistrationSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.save()
            
            # Generate tokens
            refresh = RefreshToken.for_user(user)
            tokens = {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
            
            # Create email verification token and send verification email
            verification_token = EmailVerificationToken.create_for_user(user)
            
            try:
                from apps.notifications.services import EmailService
                email_service = EmailService()
                
                verification_url = f"{request.build_absolute_uri('/')[:-1]}/verify-email/{verification_token.token}"
                email_service.send_verification_email(user, verification_url)
            except Exception:
                # Don't fail registration if email sending fails
                pass
            
            # Return user data with tokens
            user_serializer = UserSerializer(user)
            
            return Response({
                'success': True,
                'message': _('Account created successfully. Please verify your email.'),
                'data': {
                    'user': user_serializer.data,
                    'tokens': tokens
                }
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'success': False,
            'message': _('Registration failed'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    """
    User login endpoint
    """
    permission_classes = [permissions.AllowAny]
    
    @extend_schema(
        request=UserLoginSerializer,
        responses={
            200: OpenApiResponse(description="Login successful"),
            400: OpenApiResponse(description="Invalid credentials"),
        },
        description="Authenticate user and return tokens"
    )
    def post(self, request):
        """Authenticate user and return tokens"""
        serializer = UserLoginSerializer(
            data=request.data,
            context={'request': request}
        )
        
        if serializer.is_valid():
            user = serializer.validated_data['user']
            
            # Update last login
            login(request, user)
            
            # Generate tokens
            tokens = serializer.get_tokens(user)
            
            # Return user data with tokens
            user_serializer = UserSerializer(user)
            
            return Response({
                'success': True,
                'message': _('Login successful'),
                'data': {
                    'user': user_serializer.data,
                    'tokens': tokens
                }
            }, status=status.HTTP_200_OK)
        
        return Response({
            'success': False,
            'message': _('Login failed'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UserLogoutView(APIView):
    """
    User logout endpoint
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @extend_schema(
        request={'refresh_token': 'string'},
        responses={
            200: OpenApiResponse(description="Logout successful"),
            400: OpenApiResponse(description="Invalid token"),
        },
        description="Logout user and blacklist refresh token"
    )
    def post(self, request):
        """Logout user and blacklist refresh token"""
        try:
            refresh_token = request.data.get('refresh_token')
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
            
            logout(request)
            
            return Response({
                'success': True,
                'message': _('Logout successful')
            }, status=status.HTTP_200_OK)
        
        except TokenError:
            return Response({
                'success': False,
                'message': _('Invalid token')
            }, status=status.HTTP_400_BAD_REQUEST)


class TokenRefreshView(BaseTokenRefreshView):
    """
    Custom token refresh view with standardized response format
    """
    
    def post(self, request, *args, **kwargs):
        """Refresh access token"""
        try:
            response = super().post(request, *args, **kwargs)
            return Response({
                'success': True,
                'message': _('Token refreshed successfully'),
                'data': response.data
            }, status=status.HTTP_200_OK)
        
        except (TokenError, InvalidToken):
            return Response({
                'success': False,
                'message': _('Invalid or expired refresh token')
            }, status=status.HTTP_401_UNAUTHORIZED)


class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    User profile management endpoint
    """
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UserProfileUpdateSerializer
    
    def get_object(self):
        """Return the current user"""
        return self.request.user
    
    @extend_schema(
        responses={
            200: UserSerializer,
        },
        description="Get current user profile"
    )
    def get(self, request, *args, **kwargs):
        """Get current user profile"""
        user = self.get_object()
        serializer = UserSerializer(user)
        
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    
    @extend_schema(
        request=UserProfileUpdateSerializer,
        responses={
            200: OpenApiResponse(description="Profile updated successfully"),
            400: OpenApiResponse(description="Validation errors"),
        },
        description="Update user profile"
    )
    def patch(self, request, *args, **kwargs):
        """Update user profile"""
        user = self.get_object()
        serializer = self.get_serializer(user, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            
            # Return updated user data
            user_serializer = UserSerializer(user)
            
            return Response({
                'success': True,
                'message': _('Profile updated successfully'),
                'data': user_serializer.data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'success': False,
            'message': _('Profile update failed'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class PasswordChangeView(APIView):
    """
    Password change endpoint
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @extend_schema(
        request=PasswordChangeSerializer,
        responses={
            200: OpenApiResponse(description="Password changed successfully"),
            400: OpenApiResponse(description="Validation errors"),
        },
        description="Change user password"
    )
    def post(self, request):
        """Change user password"""
        serializer = PasswordChangeSerializer(
            data=request.data,
            context={'request': request}
        )
        
        if serializer.is_valid():
            serializer.save()
            
            return Response({
                'success': True,
                'message': _('Password changed successfully')
            }, status=status.HTTP_200_OK)
        
        return Response({
            'success': False,
            'message': _('Password change failed'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetRequestView(APIView):
    """
    Password reset request endpoint
    """
    permission_classes = [permissions.AllowAny]
    
    @extend_schema(
        request=PasswordResetRequestSerializer,
        responses={
            200: OpenApiResponse(description="Reset email sent"),
            400: OpenApiResponse(description="Validation errors"),
        },
        description="Request password reset email"
    )
    def post(self, request):
        """Send password reset email"""
        serializer = PasswordResetRequestSerializer(data=request.data)
        
        if serializer.is_valid():
            email = serializer.validated_data['email']
            
            try:
                user = User.objects.get(email=email)
                
                # Generate a secure token
                reset_token = PasswordResetToken.create_for_user(user)
                
                # Send email with reset link (using notifications app)
                from apps.notifications.services import EmailService
                email_service = EmailService()
                
                reset_url = f"{request.build_absolute_uri('/')[:-1]}/reset-password/{reset_token.token}"
                
                email_service.send_password_reset_email(
                    user=user,
                    reset_url=reset_url
                )
                
            except User.DoesNotExist:
                # Don't reveal if email exists or not for security
                pass
            
            return Response({
                'success': True,
                'message': _('If an account with this email exists, a password reset link has been sent.')
            }, status=status.HTTP_200_OK)
        
        return Response({
            'success': False,
            'message': _('Invalid email address'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetConfirmView(APIView):
    """
    Password reset confirmation endpoint
    """
    permission_classes = [permissions.AllowAny]
    
    @extend_schema(
        request=PasswordResetConfirmSerializer,
        responses={
            200: OpenApiResponse(description="Password reset successful"),
            400: OpenApiResponse(description="Invalid token or validation errors"),
        },
        description="Confirm password reset with token"
    )
    def post(self, request):
        """Reset password with token"""
        serializer = PasswordResetConfirmSerializer(data=request.data)
        
        if serializer.is_valid():
            token_value = serializer.validated_data['token']
            new_password = serializer.validated_data['new_password']
            
            try:
                # Validate the token
                reset_token = PasswordResetToken.objects.get(token=token_value)
                
                if not reset_token.is_valid():
                    return Response({
                        'success': False,
                        'message': _('Token has expired or is invalid')
                    }, status=status.HTTP_400_BAD_REQUEST)
                
                # Find the associated user and update password
                user = reset_token.user
                user.set_password(new_password)
                user.save()
                
                # Invalidate the token
                reset_token.use_token()
                
                # Send confirmation email
                from apps.notifications.services import EmailService
                email_service = EmailService()
                email_service.send_password_changed_email(user)
                
                return Response({
                    'success': True,
                    'message': _('Password reset successful')
                }, status=status.HTTP_200_OK)
                
            except PasswordResetToken.DoesNotExist:
                return Response({
                    'success': False,
                    'message': _('Invalid token')
                }, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({
            'success': False,
            'message': _('Password reset failed'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class EmailVerificationView(APIView):
    """
    Email verification endpoint
    """
    permission_classes = [permissions.AllowAny]
    
    @extend_schema(
        request=EmailVerificationSerializer,
        responses={
            200: OpenApiResponse(description="Email verified successfully"),
            400: OpenApiResponse(description="Invalid token"),
        },
        description="Verify user email with token"
    )
    def post(self, request):
        """Verify user email with token"""
        serializer = EmailVerificationSerializer(data=request.data)
        
        if serializer.is_valid():
            token_value = serializer.validated_data['token']
            
            try:
                # Validate the token
                verification_token = EmailVerificationToken.objects.get(token=token_value)
                
                if not verification_token.is_valid():
                    return Response({
                        'success': False,
                        'message': _('Token has expired or is invalid')
                    }, status=status.HTTP_400_BAD_REQUEST)
                
                # Find the associated user and mark as verified
                user = verification_token.user
                
                if user.is_verified:
                    return Response({
                        'success': True,
                        'message': _('Email is already verified')
                    }, status=status.HTTP_200_OK)
                
                # Mark user as verified and invalidate the token
                verification_token.use_token()
                
                # Send welcome email
                from apps.notifications.services import EmailService
                email_service = EmailService()
                email_service.send_welcome_email(user)
                
                return Response({
                    'success': True,
                    'message': _('Email verified successfully')
                }, status=status.HTTP_200_OK)
                
            except EmailVerificationToken.DoesNotExist:
                return Response({
                    'success': False,
                    'message': _('Invalid token')
                }, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({
            'success': False,
            'message': _('Email verification failed'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def user_stats_view(request):
    """
    Get user statistics
    """
    user = request.user
    
    # Calculate user statistics
    total_bookings = user.bookings.count()
    completed_bookings = user.bookings.filter(status='COMPLETED').count()
    total_orders = user.orders.count()
    completed_orders = user.orders.filter(status='COMPLETED').count()
    
    # Get loyalty tier
    from apps.loyalty.models import LoyaltyTier
    current_tier = LoyaltyTier.get_user_tier(user)
    
    stats = {
        'loyalty_points': user.loyalty_points,
        'current_tier': current_tier.name if current_tier else 'Bronze',
        'total_bookings': total_bookings,
        'completed_bookings': completed_bookings,
        'total_orders': total_orders,
        'completed_orders': completed_orders,
        'member_since': user.created_at,
        'is_verified': user.is_verified,
    }
    
    return Response({
        'success': True,
        'data': stats
    }, status=status.HTTP_200_OK)
