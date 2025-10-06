# Animations Assets

This folder contains Lottie animation files for the Travelify app.

## Animation Files

### Loading Animations
- `loading.json` - Main loading animation
- `splash_loading.json` - Splash screen loading animation

### Success/Error Animations  
- `success.json` - Success confirmation animation
- `error.json` - Error state animation
- `empty_state.json` - Empty state animation

### Travel-themed Animations
- `plane_takeoff.json` - Airplane takeoff animation
- `hotel_booking.json` - Hotel booking success animation
- `map_location.json` - Location pin animation
- `payment_success.json` - Payment completion animation

### Onboarding Animations
- `onboarding_1.json` - First onboarding screen
- `onboarding_2.json` - Second onboarding screen  
- `onboarding_3.json` - Third onboarding screen

## Usage

```dart
import 'package:lottie/lottie.dart';

// Example usage
Lottie.asset(
  'assets/animations/loading.json',
  width: 200,
  height: 200,
  fit: BoxFit.cover,
)
```

## Animation Sources

All animations should be:
- Optimized for mobile performance
- Under 100KB in size
- Compatible with Lottie Flutter
- Licensed for commercial use

## Adding New Animations

1. Place the `.json` file in this directory
2. Update this README with the new animation details
3. Add the animation to `pubspec.yaml` assets if needed
4. Test the animation on both iOS and Android
