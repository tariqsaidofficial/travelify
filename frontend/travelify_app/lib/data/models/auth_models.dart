import 'package:equatable/equatable.dart';
import 'user_model.dart';

/// Authentication response model
class AuthResponse extends Equatable {

  const AuthResponse({
    required this.success,
    required this.message,
    this.data,
    this.errors,
  });

  factory AuthResponse.fromJson(Map<String, dynamic> json) {
    return AuthResponse(
      success: json['success'] as bool? ?? false,
      message: json['message'] as String? ?? '',
      data: json['data'] != null ? AuthData.fromJson(json['data'] as Map<String, dynamic>) : null,
      errors: json['errors'] as Map<String, dynamic>?,
    );
  }
  final bool success;
  final String message;
  final AuthData? data;
  final Map<String, dynamic>? errors;

  @override
  List<Object?> get props => [success, message, data, errors];
}

/// Authentication data containing user and tokens
class AuthData extends Equatable {

  const AuthData({
    required this.user,
    required this.tokens,
  });

  factory AuthData.fromJson(Map<String, dynamic> json) {
    return AuthData(
      user: UserModel.fromJson(json['user'] as Map<String, dynamic>),
      tokens: TokenPair.fromJson(json['tokens'] as Map<String, dynamic>),
    );
  }
  final UserModel user;
  final TokenPair tokens;

  Map<String, dynamic> toJson() {
    return {
      'user': user.toJson(),
      'tokens': tokens.toJson(),
    };
  }

  @override
  List<Object?> get props => [user, tokens];
}

/// JWT Token pair
class TokenPair extends Equatable {

  const TokenPair({
    required this.accessToken,
    required this.refreshToken,
  });

  factory TokenPair.fromJson(Map<String, dynamic> json) {
    return TokenPair(
      accessToken: json['access'] as String? ?? '',
      refreshToken: json['refresh'] as String? ?? '',
    );
  }
  final String accessToken;
  final String refreshToken;

  Map<String, dynamic> toJson() {
    return {
      'access': accessToken,
      'refresh': refreshToken,
    };
  }

  @override
  List<Object?> get props => [accessToken, refreshToken];
}

/// Login request model
class LoginRequest extends Equatable {

  const LoginRequest({
    required this.email,
    required this.password,
    this.rememberMe = false,
  });
  final String email;
  final String password;
  final bool rememberMe;

  Map<String, dynamic> toJson() {
    return {
      'email': email,
      'password': password,
      'remember_me': rememberMe,
    };
  }

  @override
  List<Object?> get props => [email, password, rememberMe];
}

/// Registration request model
class RegisterRequest extends Equatable {

  const RegisterRequest({
    required this.username,
    required this.email,
    required this.firstName,
    required this.lastName,
    required this.password,
    required this.confirmPassword,
    this.phoneNumber,
    this.preferredLanguage = 'en',
    this.preferredCurrency = 'USD',
    this.termsAccepted = false,
  });
  final String username;
  final String email;
  final String firstName;
  final String lastName;
  final String password;
  final String confirmPassword;
  final String? phoneNumber;
  final String preferredLanguage;
  final String preferredCurrency;
  final bool termsAccepted;

  Map<String, dynamic> toJson() {
    return {
      'username': username,
      'email': email,
      'first_name': firstName,
      'last_name': lastName,
      'password': password,
      'confirm_password': confirmPassword,
      'phone_number': phoneNumber,
      'preferred_language': preferredLanguage,
      'preferred_currency': preferredCurrency,
      'terms_accepted': termsAccepted,
    };
  }

  @override
  List<Object?> get props => [
        username,
        email,
        firstName,
        lastName,
        password,
        confirmPassword,
        phoneNumber,
        preferredLanguage,
        preferredCurrency,
        termsAccepted,
      ];
}

/// Password change request model
class PasswordChangeRequest extends Equatable {

  const PasswordChangeRequest({
    required this.oldPassword,
    required this.newPassword,
    required this.confirmPassword,
  });
  final String oldPassword;
  final String newPassword;
  final String confirmPassword;

  Map<String, dynamic> toJson() {
    return {
      'old_password': oldPassword,
      'new_password': newPassword,
      'confirm_password': confirmPassword,
    };
  }

  @override
  List<Object?> get props => [oldPassword, newPassword, confirmPassword];
}

/// Password reset request model
class PasswordResetRequest extends Equatable {

  const PasswordResetRequest({
    required this.email,
  });
  final String email;

  Map<String, dynamic> toJson() {
    return {
      'email': email,
    };
  }

  @override
  List<Object?> get props => [email];
}

/// Password reset confirm model
class PasswordResetConfirm extends Equatable {

  const PasswordResetConfirm({
    required this.token,
    required this.newPassword,
    required this.confirmPassword,
  });
  final String token;
  final String newPassword;
  final String confirmPassword;

  Map<String, dynamic> toJson() {
    return {
      'token': token,
      'new_password': newPassword,
      'confirm_password': confirmPassword,
    };
  }

  @override
  List<Object?> get props => [token, newPassword, confirmPassword];
}

/// User profile update model
class UserProfileUpdate extends Equatable {

  const UserProfileUpdate({
    this.firstName,
    this.lastName,
    this.phoneNumber,
    this.profilePicture,
    this.preferredLanguage,
    this.preferredCurrency,
    this.profile,
  });
  final String? firstName;
  final String? lastName;
  final String? phoneNumber;
  final String? profilePicture;
  final String? preferredLanguage;
  final String? preferredCurrency;
  final UserProfileData? profile;

  Map<String, dynamic> toJson() {
    final Map<String, dynamic> data = {};
    
    if (firstName != null) data['first_name'] = firstName;
    if (lastName != null) data['last_name'] = lastName;
    if (phoneNumber != null) data['phone_number'] = phoneNumber;
    if (profilePicture != null) data['profile_picture'] = profilePicture;
    if (preferredLanguage != null) data['preferred_language'] = preferredLanguage;
    if (preferredCurrency != null) data['preferred_currency'] = preferredCurrency;
    if (profile != null) data['profile'] = profile!.toJson();
    
    return data;
  }

  @override
  List<Object?> get props => [
        firstName,
        lastName,
        phoneNumber,
        profilePicture,
        preferredLanguage,
        preferredCurrency,
        profile,
      ];
}

/// User profile data model
class UserProfileData extends Equatable {

  const UserProfileData({
    this.bio,
    this.birthDate,
    this.address,
    this.city,
    this.country,
    this.postalCode,
    this.emailNotifications = true,
    this.smsNotifications = false,
    this.pushNotifications = true,
    this.marketingEmails = false,
  });

  factory UserProfileData.fromJson(Map<String, dynamic> json) {
    return UserProfileData(
      bio: json['bio'] as String?,
      birthDate: json['birth_date'] != null ? DateTime.parse(json['birth_date'] as String) : null,
      address: json['address'] as String?,
      city: json['city'] as String?,
      country: json['country'] as String?,
      postalCode: json['postal_code'] as String?,
      emailNotifications: json['email_notifications'] as bool? ?? true,
      smsNotifications: json['sms_notifications'] as bool? ?? false,
      pushNotifications: json['push_notifications'] as bool? ?? true,
      marketingEmails: json['marketing_emails'] as bool? ?? false,
    );
  }
  final String? bio;
  final DateTime? birthDate;
  final String? address;
  final String? city;
  final String? country;
  final String? postalCode;
  final bool emailNotifications;
  final bool smsNotifications;
  final bool pushNotifications;
  final bool marketingEmails;

  Map<String, dynamic> toJson() {
    return {
      'bio': bio,
      'birth_date': birthDate?.toIso8601String(),
      'address': address,
      'city': city,
      'country': country,
      'postal_code': postalCode,
      'email_notifications': emailNotifications,
      'sms_notifications': smsNotifications,
      'push_notifications': pushNotifications,
      'marketing_emails': marketingEmails,
    };
  }

  @override
  List<Object?> get props => [
        bio,
        birthDate,
        address,
        city,
        country,
        postalCode,
        emailNotifications,
        smsNotifications,
        pushNotifications,
        marketingEmails,
      ];
}

/// User statistics model
class UserStats extends Equatable {

  const UserStats({
    required this.loyaltyPoints,
    required this.currentTier,
    required this.totalBookings,
    required this.completedBookings,
    required this.totalOrders,
    required this.completedOrders,
    required this.memberSince,
    required this.isVerified,
  });

  factory UserStats.fromJson(Map<String, dynamic> json) {
    return UserStats(
      loyaltyPoints: json['loyalty_points'] as int? ?? 0,
      currentTier: json['current_tier'] as String? ?? 'Bronze',
      totalBookings: json['total_bookings'] as int? ?? 0,
      completedBookings: json['completed_bookings'] as int? ?? 0,
      totalOrders: json['total_orders'] as int? ?? 0,
      completedOrders: json['completed_orders'] as int? ?? 0,
      memberSince: DateTime.parse(json['member_since'] as String),
      isVerified: json['is_verified'] as bool? ?? false,
    );
  }
  final int loyaltyPoints;
  final String currentTier;
  final int totalBookings;
  final int completedBookings;
  final int totalOrders;
  final int completedOrders;
  final DateTime memberSince;
  final bool isVerified;

  @override
  List<Object?> get props => [
        loyaltyPoints,
        currentTier,
        totalBookings,
        completedBookings,
        totalOrders,
        completedOrders,
        memberSince,
        isVerified,
      ];
}

/// API Response wrapper
class ApiResponse<T> extends Equatable {

  const ApiResponse({
    required this.success,
    required this.message,
    this.data,
    this.errors,
    this.metadata,
  });

  factory ApiResponse.fromJson(
    Map<String, dynamic> json,
    T Function(Map<String, dynamic>)? fromJsonT,
  ) {
    return ApiResponse<T>(
      success: json['success'] as bool? ?? false,
      message: json['message'] as String? ?? '',
      data: json['data'] != null && fromJsonT != null 
          ? fromJsonT(json['data'] as Map<String, dynamic>) 
          : json['data'] as T?,
      errors: json['errors'] as Map<String, dynamic>?,
      metadata: json['metadata'] as Map<String, dynamic>?,
    );
  }
  final bool success;
  final String message;
  final T? data;
  final Map<String, dynamic>? errors;
  final Map<String, dynamic>? metadata;

  @override
  List<Object?> get props => [success, message, data, errors, metadata];
}
