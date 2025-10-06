import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:travelify_app/main.dart' as app;

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  group('Authentication Flow Integration Tests', () {
    testWidgets('complete login flow', (WidgetTester tester) async {
      // Launch the app
      app.main();
      await tester.pumpAndSettle();

      // Verify we're on the login screen
      expect(find.text('Welcome Back'), findsOneWidget);

      // Enter valid credentials
      await tester.enterText(
        find.byKey(const Key('email_field')),
        'test@example.com',
      );
      await tester.enterText(
        find.byKey(const Key('password_field')),
        'password123',
      );

      // Tap login button
      await tester.tap(find.byKey(const Key('login_button')));
      await tester.pumpAndSettle();

      // Verify successful login (should navigate to home screen)
      expect(find.text('Welcome to Travelify'), findsOneWidget);
    });

    testWidgets('complete registration flow', (WidgetTester tester) async {
      // Launch the app
      app.main();
      await tester.pumpAndSettle();

      // Navigate to register screen
      await tester.tap(find.text('Don\'t have an account? Register'));
      await tester.pumpAndSettle();

      // Verify we're on the register screen
      expect(find.text('Create Account'), findsOneWidget);

      // Fill registration form
      await tester.enterText(
        find.byKey(const Key('first_name_field')),
        'John',
      );
      await tester.enterText(
        find.byKey(const Key('last_name_field')),
        'Doe',
      );
      await tester.enterText(
        find.byKey(const Key('email_field')),
        'john.doe@example.com',
      );
      await tester.enterText(
        find.byKey(const Key('password_field')),
        'password123',
      );
      await tester.enterText(
        find.byKey(const Key('confirm_password_field')),
        'password123',
      );

      // Tap register button
      await tester.tap(find.byKey(const Key('register_button')));
      await tester.pumpAndSettle();

      // Verify successful registration
      expect(find.text('Welcome to Travelify'), findsOneWidget);
    });

    testWidgets('forgot password flow', (WidgetTester tester) async {
      // Launch the app
      app.main();
      await tester.pumpAndSettle();

      // Navigate to forgot password screen
      await tester.tap(find.text('Forgot Password?'));
      await tester.pumpAndSettle();

      // Verify we're on the forgot password screen
      expect(find.text('Reset Password'), findsOneWidget);

      // Enter email
      await tester.enterText(
        find.byKey(const Key('email_field')),
        'test@example.com',
      );

      // Tap send reset link button
      await tester.tap(find.byKey(const Key('send_reset_button')));
      await tester.pumpAndSettle();

      // Verify success message
      expect(find.text('Reset link sent to your email'), findsOneWidget);
    });

    testWidgets('logout flow', (WidgetTester tester) async {
      // Launch the app and login first
      app.main();
      await tester.pumpAndSettle();

      // Login
      await tester.enterText(
        find.byKey(const Key('email_field')),
        'test@example.com',
      );
      await tester.enterText(
        find.byKey(const Key('password_field')),
        'password123',
      );
      await tester.tap(find.byKey(const Key('login_button')));
      await tester.pumpAndSettle();

      // Navigate to profile screen
      await tester.tap(find.byIcon(Icons.person));
      await tester.pumpAndSettle();

      // Tap logout button
      await tester.tap(find.text('Logout'));
      await tester.pumpAndSettle();

      // Verify we're back to login screen
      expect(find.text('Welcome Back'), findsOneWidget);
    });

    testWidgets('validation error handling', (WidgetTester tester) async {
      // Launch the app
      app.main();
      await tester.pumpAndSettle();

      // Try to login without entering credentials
      await tester.tap(find.byKey(const Key('login_button')));
      await tester.pump();

      // Verify validation errors are shown
      expect(find.text('Please enter your email'), findsOneWidget);
      expect(find.text('Please enter your password'), findsOneWidget);

      // Enter invalid email
      await tester.enterText(
        find.byKey(const Key('email_field')),
        'invalid_email',
      );
      await tester.tap(find.byKey(const Key('login_button')));
      await tester.pump();

      // Verify email validation error
      expect(find.text('Please enter a valid email'), findsOneWidget);
    });

    testWidgets('network error handling', (WidgetTester tester) async {
      // This test would require mocking network responses
      // or testing with a test server that can simulate errors
      
      // Launch the app
      app.main();
      await tester.pumpAndSettle();

      // Enter credentials that would trigger a network error
      await tester.enterText(
        find.byKey(const Key('email_field')),
        'network_error@example.com',
      );
      await tester.enterText(
        find.byKey(const Key('password_field')),
        'password123',
      );

      // Tap login button
      await tester.tap(find.byKey(const Key('login_button')));
      await tester.pumpAndSettle();

      // Verify error message is shown
      expect(find.text('Network error. Please try again.'), findsOneWidget);
    });
  });
}
