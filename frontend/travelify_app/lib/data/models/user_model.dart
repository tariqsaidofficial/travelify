import 'package:equatable/equatable.dart';

class UserModel extends Equatable {

  const UserModel({
    required this.id,
    required this.email,
    required this.firstName,
    required this.lastName,
    this.phoneNumber,
    required this.role,
    required this.isVerified,
    required this.isActive,
    required this.loyaltyPoints,
    this.profilePicture,
    required this.preferredLanguage,
    required this.preferredCurrency,
    required this.createdAt,
    required this.updatedAt,
    this.lastLogin,
  });

  factory UserModel.fromJson(Map<String, dynamic> json) {
    return UserModel(
      id: json['user_id'] ?? json['id'] ?? '',
      email: json['email'] ?? '',
      firstName: json['first_name'] ?? '',
      lastName: json['last_name'] ?? '',
      phoneNumber: json['phone_number'],
      role: json['role'] ?? 'USER',
      isVerified: json['is_verified'] ?? false,
      isActive: json['is_active'] ?? true,
      loyaltyPoints: json['loyalty_points'] ?? 0,
      profilePicture: json['profile_picture'],
      preferredLanguage: json['preferred_language'] ?? 'en',
      preferredCurrency: json['preferred_currency'] ?? 'USD',
      createdAt: DateTime.parse(json['created_at'] ?? DateTime.now().toIso8601String()),
      updatedAt: DateTime.parse(json['updated_at'] ?? DateTime.now().toIso8601String()),
      lastLogin: json['last_login'] != null ? DateTime.parse(json['last_login']) : null,
    );
  }
  final String id;
  final String email;
  final String firstName;
  final String lastName;
  final String? phoneNumber;
  final String role;
  final bool isVerified;
  final bool isActive;
  final int loyaltyPoints;
  final String? profilePicture;
  final String preferredLanguage;
  final String preferredCurrency;
  final DateTime createdAt;
  final DateTime updatedAt;
  final DateTime? lastLogin;

  String get fullName => '$firstName $lastName';
  
  String get initials {
    return '${firstName.isNotEmpty ? firstName[0] : ''}${lastName.isNotEmpty ? lastName[0] : ''}'.toUpperCase();
  }

  Map<String, dynamic> toJson() {
    return {
      'user_id': id,
      'email': email,
      'first_name': firstName,
      'last_name': lastName,
      'phone_number': phoneNumber,
      'role': role,
      'is_verified': isVerified,
      'is_active': isActive,
      'loyalty_points': loyaltyPoints,
      'profile_picture': profilePicture,
      'preferred_language': preferredLanguage,
      'preferred_currency': preferredCurrency,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
      'last_login': lastLogin?.toIso8601String(),
    };
  }

  UserModel copyWith({
    String? id,
    String? email,
    String? firstName,
    String? lastName,
    String? phoneNumber,
    String? role,
    bool? isVerified,
    bool? isActive,
    int? loyaltyPoints,
    String? profilePicture,
    String? preferredLanguage,
    String? preferredCurrency,
    DateTime? createdAt,
    DateTime? updatedAt,
    DateTime? lastLogin,
  }) {
    return UserModel(
      id: id ?? this.id,
      email: email ?? this.email,
      firstName: firstName ?? this.firstName,
      lastName: lastName ?? this.lastName,
      phoneNumber: phoneNumber ?? this.phoneNumber,
      role: role ?? this.role,
      isVerified: isVerified ?? this.isVerified,
      isActive: isActive ?? this.isActive,
      loyaltyPoints: loyaltyPoints ?? this.loyaltyPoints,
      profilePicture: profilePicture ?? this.profilePicture,
      preferredLanguage: preferredLanguage ?? this.preferredLanguage,
      preferredCurrency: preferredCurrency ?? this.preferredCurrency,
      createdAt: createdAt ?? this.createdAt,
      updatedAt: updatedAt ?? this.updatedAt,
      lastLogin: lastLogin ?? this.lastLogin,
    );
  }

  @override
  List<Object?> get props => [
        id,
        email,
        firstName,
        lastName,
        phoneNumber,
        role,
        isVerified,
        isActive,
        loyaltyPoints,
        profilePicture,
        preferredLanguage,
        preferredCurrency,
        createdAt,
        updatedAt,
        lastLogin,
      ];
}

// User roles enum
enum UserRole {
  guest('GUEST'),
  user('USER'),
  admin('ADMIN'),
  hotelOwner('HOTEL_OWNER'),
  seller('SELLER');

  const UserRole(this.value);
  final String value;

  static UserRole fromString(String value) {
    return UserRole.values.firstWhere(
      (role) => role.value == value,
      orElse: () => UserRole.user,
    );
  }
}
