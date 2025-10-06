import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:mockito/mockito.dart';
import 'package:travelify_app/presentation/screens/auth/login_screen.dart';
import 'package:travelify_app/presentation/providers/auth_provider.dart';
import 'package:travelify_app/data/repositories/auth_repository.dart';

import '../mocks/mock_auth_repository.dart';

void main() {
  group('LoginScreen Widget Tests', () {
    late MockAuthRepositoryImpl mockAuthRepository;

    setUp(() {
      mockAuthRepository = MockAuthRepositoryImpl();
    });

    Widget createWidgetUnderTest() {
      return ProviderScope(
        overrides: [
          authRepositoryProvider.overrideWithValue(mockAuthRepository),
        ],
        child: MaterialApp(
          home: const LoginScreen(),
        ),
      );
    }

    testWidgets('should display login form elements', (WidgetTester tester) async {
      // arrange & act
      await tester.pumpWidget(createWidgetUnderTest());

      // assert
      expect(find.text('Welcome Back'), findsOneWidget);
      expect(find.text('Sign in to your account'), findsOneWidget);
      expect(find.byType(TextFormField), findsNWidgets(2)); // Email and password fields
      expect(find.text('Login'), findsOneWidget);
      expect(find.text('Forgot Password?'), findsOneWidget);
      expect(find.text('Don\'t have an account? Register'), findsOneWidget);
    });

    testWidgets('should show validation errors for empty fields', (WidgetTester tester) async {
      // arrange
      await tester.pumpWidget(createWidgetUnderTest());

      // act
      await tester.tap(find.text('Login'));
      await tester.pump();

      // assert
      expect(find.text('Please enter your email'), findsOneWidget);
      expect(find.text('Please enter your password'), findsOneWidget);
    });

    testWidgets('should show validation error for invalid email', (WidgetTester tester) async {
      // arrange
      await tester.pumpWidget(createWidgetUnderTest());

      // act
      await tester.enterText(find.byType(TextFormField).first, 'invalid_email');
      await tester.enterText(find.byType(TextFormField).last, 'password123');
      await tester.tap(find.text('Login'));
      await tester.pump();

      // assert
      expect(find.text('Please enter a valid email'), findsOneWidget);
    });

    testWidgets('should attempt login with valid credentials', (WidgetTester tester) async {
      // arrange
      await tester.pumpWidget(createWidgetUnderTest());

      // act
      await tester.enterText(find.byType(TextFormField).first, 'test@example.com');
      await tester.enterText(find.byType(TextFormField).last, 'password123');
      await tester.tap(find.text('Login'));
      await tester.pump();

      // assert
      verify(mockAuthRepository.login('test@example.com', 'password123')).called(1);
    });

    testWidgets('should show loading indicator during login', (WidgetTester tester) async {
      // arrange
      when(mockAuthRepository.login(any, any))
          .thenAnswer((_) async => Future.delayed(const Duration(seconds: 1)));
      
      await tester.pumpWidget(createWidgetUnderTest());

      // act
      await tester.enterText(find.byType(TextFormField).first, 'test@example.com');
      await tester.enterText(find.byType(TextFormField).last, 'password123');
      await tester.tap(find.text('Login'));
      await tester.pump();

      // assert
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
    });

    testWidgets('should toggle password visibility', (WidgetTester tester) async {
      // arrange
      await tester.pumpWidget(createWidgetUnderTest());

      // act
      final passwordField = find.byType(TextFormField).last;
      final visibilityToggle = find.descendant(
        of: passwordField,
        matching: find.byIcon(Icons.visibility_off),
      );

      await tester.tap(visibilityToggle);
      await tester.pump();

      // assert
      expect(find.byIcon(Icons.visibility), findsOneWidget);
    });

    testWidgets('should navigate to register screen when register link is tapped', (WidgetTester tester) async {
      // arrange
      await tester.pumpWidget(createWidgetUnderTest());

      // act
      await tester.tap(find.text('Don\'t have an account? Register'));
      await tester.pumpAndSettle();

      // assert
      // This would need to be implemented based on your navigation logic
      // expect(find.byType(RegisterScreen), findsOneWidget);
    });

    testWidgets('should navigate to forgot password screen when link is tapped', (WidgetTester tester) async {
      // arrange
      await tester.pumpWidget(createWidgetUnderTest());

      // act
      await tester.tap(find.text('Forgot Password?'));
      await tester.pumpAndSettle();

      // assert
      // This would need to be implemented based on your navigation logic
      // expect(find.byType(ForgotPasswordScreen), findsOneWidget);
    });
  });
}
