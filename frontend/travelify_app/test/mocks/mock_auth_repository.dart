import 'package:mockito/mockito.dart';
import 'package:dartz/dartz.dart';
import 'package:travelify_app/domain/entities/user_entity.dart';
import 'package:travelify_app/domain/repositories/auth_repository.dart';
import 'package:travelify_app/core/errors/failures.dart';

class MockAuthRepository extends Mock implements AuthRepository {
  static final _testUser = UserEntity(
    id: 'test-id',
    email: 'test@example.com',
    firstName: 'Test',
    lastName: 'User',
    phoneNumber: '+1234567890',
    role: 'user',
    isVerified: true,
    isActive: true,
    loyaltyPoints: 100,
    profilePicture: null,
    preferredLanguage: 'en',
    preferredCurrency: 'USD',
    createdAt: DateTime(2023, 1, 1),
    updatedAt: DateTime(2023, 1, 1),
    lastLogin: null,
  );

  @override
  Future<Either<Failure, UserEntity>> login(String email, String password) async {
    return Right(_testUser);
  }

  @override
  Future<Either<Failure, UserEntity>> register(Map<String, dynamic> userData) async {
    return Right(_testUser.copyWith(
      email: userData['email'] as String?,
      firstName: userData['firstName'] as String?,
      lastName: userData['lastName'] as String?,
      phoneNumber: userData['phoneNumber'] as String?,
      isVerified: false,
    ));
  }

  @override
  Future<Either<Failure, void>> logout() async {
    return const Right(null);
  }

  @override
  Future<Either<Failure, UserEntity>> getCurrentUser() async {
    return Right(_testUser);
  }

  @override
  Future<Either<Failure, void>> forgotPassword(String email) async {
    return const Right(null);
  }

  @override
  Future<Either<Failure, void>> resetPassword(String token, String newPassword) async {
    return const Right(null);
  }

  @override
  Future<Either<Failure, UserEntity>> updateProfile(Map<String, dynamic> userData) async {
    return Right(_testUser);
  }

  @override
  Future<Either<Failure, void>> changePassword(String currentPassword, String newPassword) async {
    return const Right(null);
  }

  @override
  Future<Either<Failure, void>> verifyEmail(String token) async {
    return const Right(null);
  }

  @override
  Future<bool> isLoggedIn() async {
    return true;
  }

  @override
  Future<String?> getAuthToken() async {
    return 'mock-token';
  }
}
