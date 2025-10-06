import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import 'route_names.dart';
import '../../presentation/screens/splash_screen.dart';
import '../../presentation/screens/auth/login_screen.dart';
import '../../presentation/screens/auth/register_screen.dart';
import '../../presentation/screens/auth/forgot_password_screen.dart';
import '../../presentation/screens/home/home_screen.dart';
import '../../presentation/screens/hotels/hotel_list_screen.dart';
import '../../presentation/screens/hotels/hotel_detail_screen.dart';
import '../../presentation/screens/booking/booking_screen.dart';
import '../../presentation/screens/booking/booking_history_screen.dart';
import '../../presentation/screens/commerce/products_screen.dart';
import '../../presentation/screens/commerce/product_detail_screen.dart';
import '../../presentation/screens/profile/profile_screen.dart';
import '../../presentation/screens/profile/settings_screen.dart';
import '../../presentation/screens/onboarding/onboarding_screen.dart';
import '../../presentation/screens/error/not_found_screen.dart';
import '../../presentation/providers/auth_provider.dart';

// Router provider
final routerProvider = Provider<GoRouter>((ref) {
  final authState = ref.watch(authProvider);
  
  return GoRouter(
    initialLocation: RouteNames.root,
    debugLogDiagnostics: true,
    redirect: (context, state) {
      final currentPath = state.uri.toString();
      final isLoggedIn = authState.isAuthenticated;
      final isSplash = currentPath == RouteNames.root;
      final isOnboarding = currentPath == RouteNames.onboarding;
      final isAuth = currentPath.startsWith('/auth') || 
                     currentPath == RouteNames.login ||
                     currentPath == RouteNames.register ||
                     currentPath == RouteNames.forgotPassword;
      
      // Don't redirect from splash screen - let it handle navigation
      if (isSplash) {
        return null;
      }
      
      // Show onboarding for first-time users
      if (!authState.hasSeenOnboarding && !isOnboarding) {
        return RouteNames.onboarding;
      }
      
      // Redirect to login if not authenticated and trying to access protected routes
      if (!isLoggedIn && !isAuth && !isOnboarding) {
        return RouteNames.login;
      }
      
      // Redirect to home if authenticated and trying to access auth routes
      if (isLoggedIn && (isAuth || isOnboarding)) {
        return RouteNames.home;
      }
      
      return null;
    },
    routes: [
      // Root route - Splash Screen
      GoRoute(
        path: RouteNames.root,
        name: 'splash',
        builder: (context, state) => const SplashScreen(),
      ),
      
      // Onboarding
      GoRoute(
        path: RouteNames.onboarding,
        name: 'onboarding',
        builder: (context, state) => const OnboardingScreen(),
      ),
      
      // Authentication routes
      GoRoute(
        path: RouteNames.login,
        name: 'login',
        builder: (context, state) => const LoginScreen(),
      ),
      GoRoute(
        path: RouteNames.register,
        name: 'register',
        builder: (context, state) => const RegisterScreen(),
      ),
      GoRoute(
        path: RouteNames.forgotPassword,
        name: 'forgot-password',
        builder: (context, state) => const ForgotPasswordScreen(),
      ),
      
      // Main navigation routes
      GoRoute(
        path: RouteNames.home,
        name: 'home',
        builder: (context, state) => const HomeScreen(),
      ),
      
      // Hotels routes
      GoRoute(
        path: RouteNames.hotels,
        name: 'hotels',
        builder: (context, state) => const HotelListScreen(),
        routes: [
          GoRoute(
            path: ':hotelId',
            name: 'hotel-details',
            builder: (context, state) {
              final hotelId = state.pathParameters['hotelId']!;
              return HotelDetailScreen(hotelId: hotelId);
            },
            routes: [
              GoRoute(
                path: 'booking',
                name: 'hotel-booking',
                builder: (context, state) {
                  final hotelId = state.pathParameters['hotelId']!;
                  return BookingScreen(hotelId: hotelId);
                },
              ),
            ],
          ),
        ],
      ),
      
      // Bookings routes
      GoRoute(
        path: RouteNames.bookings,
        name: 'bookings',
        builder: (context, state) => const BookingHistoryScreen(),
        routes: [
          GoRoute(
            path: ':bookingId',
            name: 'booking-details',
            builder: (context, state) {
              final bookingId = state.pathParameters['bookingId']!;
              return BookingDetailScreen(bookingId: bookingId);
            },
          ),
        ],
      ),
      
      // Commerce routes
      GoRoute(
        path: RouteNames.commerce,
        name: 'commerce',
        builder: (context, state) => const ProductsScreen(),
        routes: [
          GoRoute(
            path: 'products/:productId',
            name: 'product-details',
            builder: (context, state) {
              final productId = state.pathParameters['productId']!;
              return ProductDetailScreen(productId: productId);
            },
          ),
        ],
      ),
      
      // Profile routes
      GoRoute(
        path: RouteNames.profile,
        name: 'profile',
        builder: (context, state) => const ProfileScreen(),
        routes: [
          GoRoute(
            path: 'settings',
            name: 'settings',
            builder: (context, state) => const SettingsScreen(),
          ),
        ],
      ),
      
      // Error routes
      GoRoute(
        path: RouteNames.notFound,
        name: 'not-found',
        builder: (context, state) => const NotFoundScreen(),
      ),
    ],
    
    // Error handler
    errorBuilder: (context, state) => NotFoundScreen(
      error: state.error?.toString(),
    ),
  );
});

// Navigation helper class
class AppRouter {
  static final _rootNavigatorKey = GlobalKey<NavigatorState>();
  
  static GlobalKey<NavigatorState> get rootNavigatorKey => _rootNavigatorKey;
  
  // Navigation methods
  static void go(String location) {
    GoRouter.of(_rootNavigatorKey.currentContext!).go(location);
  }
  
  static void push(String location) {
    GoRouter.of(_rootNavigatorKey.currentContext!).push(location);
  }
  
  static void pop() {
    GoRouter.of(_rootNavigatorKey.currentContext!).pop();
  }
  
  static void replace(String location) {
    GoRouter.of(_rootNavigatorKey.currentContext!).pushReplacement(location);
  }
  
  // Specific navigation methods
  static void goToLogin() => go(RouteNames.login);
  static void goToRegister() => go(RouteNames.register);
  static void goToHome() => go(RouteNames.home);
  static void goToHotels() => go(RouteNames.hotels);
  static void goToProfile() => go(RouteNames.profile);
  
  static void goToHotelDetails(String hotelId) {
    go(RouteNames.getHotelDetails(hotelId));
  }
  
  static void goToBookingDetails(String bookingId) {
    go(RouteNames.getBookingDetails(bookingId));
  }
  
  static void goToProductDetails(String productId) {
    go(RouteNames.getProductDetails(productId));
  }
}
