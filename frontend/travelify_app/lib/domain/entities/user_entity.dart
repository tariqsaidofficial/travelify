import 'package:equatable/equatable.dart';

class UserEntity extends Equatable {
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

  String get fullName => '$firstName $lastName';
  
  String get initials {
    return '${firstName.isNotEmpty ? firstName[0] : ''}${lastName.isNotEmpty ? lastName[0] : ''}'.toUpperCase();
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
