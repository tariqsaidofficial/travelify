import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:mockito/mockito.dart';
import 'package:mockito/annotations.dart';
import 'package:travelify_app/data/repositories/auth_repository.dart';
import 'package:travelify_app/data/models/user_model.dart';
import 'package:travelify_app/presentation/providers/auth_provider.dart';

import 'auth_provider_test.mocks.dart';

@GenerateMocks([AuthRepositoryImpl])
void main() {
  group('AuthProvider', () {
    late MockAuthRepositoryImpl mockAuthRepository;
    late ProviderContainer container;

    setUp(() {
      mockAuthRepository = MockAuthRepositoryImpl();
      container = ProviderContainer(
        overrides: [
          authRepositoryProvider.overrideWithValue(mockAuthRepository),
        ],
      );
    });

    tearDown(() {
      container.dispose();
    });

    const tUserModel = UserModel(
      id: '1',
      email: 'test@example.com',
      firstName: 'John',
      lastName: 'Doe',
      role: 'customer',
      isVerified: true,
      isActive: true,
      loyaltyPoints: 100,
      preferredLanguage: 'en',
      preferredCurrency: 'USD',
      createdAt: DateTime.parse('2023-01-01T00:00:00Z'),
      updatedAt: DateTime.parse('2023-01-01T00:00:00Z'),
    );

    test('initial state should be unauthenticated', () {
      // arrange & act
      final authState = container.read(authProvider);

      // assert
      expect(authState.isAuthenticated, false);
      expect(authState.user, null);
      expect(authState.isLoading, false);
      expect(authState.error, null);
    });

    test('should login successfully', () async {
      // arrange
      when(mockAuthRepository.login('test@example.com', 'password'))
          .thenAnswer((_) async => tUserModel);

      // act
      final notifier = container.read(authProvider.notifier);
      final result = await notifier.login('test@example.com', 'password');

      // assert
      expect(result, true);
      final authState = container.read(authProvider);
      expect(authState.isAuthenticated, true);
      expect(authState.user, tUserModel);
      expect(authState.isLoading, false);
      expect(authState.error, null);
    });

    test('should handle login failure', () async {
      // arrange
      when(mockAuthRepository.login('test@example.com', 'wrong_password'))
          .thenThrow(Exception('Invalid credentials'));

      // act
      final notifier = container.read(authProvider.notifier);
      final result = await notifier.login('test@example.com', 'wrong_password');

      // assert
      expect(result, false);
      final authState = container.read(authProvider);
      expect(authState.isAuthenticated, false);
      expect(authState.user, null);
      expect(authState.isLoading, false);
      expect(authState.error, isNotNull);
    });

    test('should logout successfully', () async {
      // arrange
      when(mockAuthRepository.logout()).thenAnswer((_) async => {});

      // First login
      when(mockAuthRepository.login('test@example.com', 'password'))
          .thenAnswer((_) async => tUserModel);
      
      final notifier = container.read(authProvider.notifier);
      await notifier.login('test@example.com', 'password');

      // act
      await notifier.logout();

      // assert
      final authState = container.read(authProvider);
      expect(authState.isAuthenticated, false);
      expect(authState.user, null);
      expect(authState.isLoading, false);
      expect(authState.error, null);
    });

    test('should register successfully', () async {
      // arrange
      final userData = {
        'first_name': 'John',
        'last_name': 'Doe',
        'email': 'test@example.com',
        'password': 'password',
      };

      when(mockAuthRepository.register(userData))
          .thenAnswer((_) async => tUserModel);

      // act
      final notifier = container.read(authProvider.notifier);
      final result = await notifier.register(userData);

      // assert
      expect(result, true);
      final authState = container.read(authProvider);
      expect(authState.isAuthenticated, true);
      expect(authState.user, tUserModel);
      expect(authState.isLoading, false);
      expect(authState.error, null);
    });

    test('should handle register failure', () async {
      // arrange
      final userData = {
        'first_name': 'John',
        'last_name': 'Doe',
        'email': 'invalid_email',
        'password': 'password',
      };

      when(mockAuthRepository.register(userData))
          .thenThrow(Exception('Invalid email'));

      // act
      final notifier = container.read(authProvider.notifier);
      final result = await notifier.register(userData);

      // assert
      expect(result, false);
      final authState = container.read(authProvider);
      expect(authState.isAuthenticated, false);
      expect(authState.user, null);
      expect(authState.isLoading, false);
      expect(authState.error, isNotNull);
    });

    test('should clear error', () async {
      // arrange
      when(mockAuthRepository.login('test@example.com', 'wrong_password'))
          .thenThrow(Exception('Invalid credentials'));

      final notifier = container.read(authProvider.notifier);
      await notifier.login('test@example.com', 'wrong_password');

      // act
      notifier.clearError();

      // assert
      final authState = container.read(authProvider);
      expect(authState.error, null);
    });
  });
}
