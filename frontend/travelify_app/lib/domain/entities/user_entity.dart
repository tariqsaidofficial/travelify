import 'package:equatable/equatable.dart';

class UserEntity extends Equatable {

  const UserEntity({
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

  UserEntity copyWith({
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
    return UserEntity(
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
