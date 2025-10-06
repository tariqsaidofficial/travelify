import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class HotelDetailScreen extends ConsumerWidget {
  final String hotelId;
  
  const HotelDetailScreen({
    super.key,
    required this.hotelId,
  });

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Hotel Details'),
      ),
      body: Center(
        child: Text('Hotel Detail Screen - Hotel ID: $hotelId'),
      ),
    );
  }
}
