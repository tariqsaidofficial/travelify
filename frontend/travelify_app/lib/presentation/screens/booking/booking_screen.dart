import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class BookingScreen extends ConsumerWidget {
  final String hotelId;
  
  const BookingScreen({
    super.key,
    required this.hotelId,
  });

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Book Hotel'),
      ),
      body: Center(
        child: Text('Booking Screen - Hotel ID: $hotelId'),
      ),
    );
  }
}

class BookingDetailScreen extends ConsumerWidget {
  final String bookingId;
  
  const BookingDetailScreen({
    super.key,
    required this.bookingId,
  });

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Booking Details'),
      ),
      body: Center(
        child: Text('Booking Detail Screen - Booking ID: $bookingId'),
      ),
    );
  }
}
