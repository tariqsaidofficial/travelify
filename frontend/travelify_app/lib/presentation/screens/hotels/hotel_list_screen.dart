import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class HotelListScreen extends ConsumerWidget {
  const HotelListScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Hotels'),
      ),
      body: const Center(
        child: Text('Hotel List Screen - Coming Soon!'),
      ),
    );
  }
}
