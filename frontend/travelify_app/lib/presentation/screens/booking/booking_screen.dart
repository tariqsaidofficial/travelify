import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class BookingScreen extends ConsumerWidget {
  
  const BookingScreen({
    required this.hotelId, super.key,
  });
  final String hotelId;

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
  
  const BookingDetailScreen({
    required this.bookingId, super.key,
  });
  final String bookingId;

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
