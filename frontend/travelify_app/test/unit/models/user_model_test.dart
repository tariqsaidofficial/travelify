import 'package:flutter_test/flutter_test.dart';
import 'package:travelify_app/data/models/user_model.dart';

void main() {
  group('UserModel', () {
    const tUserJson = {
      'id': '1',
      'email': 'test@example.com',
      'first_name': 'John',
      'last_name': 'Doe',
      'phone_number': '+1234567890',
      'role': 'customer',
      'is_verified': true,
      'is_active': true,
      'loyalty_points': 100,
      'profile_picture': 'https://example.com/avatar.jpg',
      'preferred_language': 'en',
      'preferred_currency': 'USD',
      'created_at': '2023-01-01T00:00:00Z',
      'updated_at': '2023-01-01T00:00:00Z',
      'last_login': '2023-01-01T00:00:00Z',
    };

    const tUserModel = UserModel(
      id: '1',
      email: 'test@example.com',
      firstName: 'John',
      lastName: 'Doe',
      phoneNumber: '+1234567890',
      role: 'customer',
      isVerified: true,
      isActive: true,
      loyaltyPoints: 100,
      profilePicture: 'https://example.com/avatar.jpg',
      preferredLanguage: 'en',
      preferredCurrency: 'USD',
      createdAt: DateTime.parse('2023-01-01T00:00:00Z'),
      updatedAt: DateTime.parse('2023-01-01T00:00:00Z'),
      lastLogin: DateTime.parse('2023-01-01T00:00:00Z'),
    );

    test('should create UserModel from JSON', () {
      // act
      final result = UserModel.fromJson(tUserJson);

      // assert
      expect(result, equals(tUserModel));
    });

    test('should convert UserModel to JSON', () {
      // act
      final result = tUserModel.toJson();

      // assert
      expect(result, equals(tUserJson));
    });

    test('should return correct full name', () {
      // act
      const result = tUserModel.fullName;

      // assert
      expect(result, equals('John Doe'));
    });

    test('should return correct initials', () {
      // act
      const result = tUserModel.initials;

      // assert
      expect(result, equals('JD'));
    });

    test('should support value equality', () {
      // arrange
      const tUserModel1 = UserModel(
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

      const tUserModel2 = UserModel(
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

      // assert
      expect(tUserModel1, equals(tUserModel2));
    });
  });
}
