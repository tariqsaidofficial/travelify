import 'package:flutter/material.dart';
import '../../../../core/constants/app_colors.dart';

class GuestSelectorWidget extends StatelessWidget {

  const GuestSelectorWidget({
    super.key,
    required this.adults,
    required this.children,
    required this.rooms,
    required this.onAdultsChanged,
    required this.onChildrenChanged,
    required this.onRoomsChanged,
    this.maxGuests = 10,
    this.maxRooms = 5,
  });
  final int adults;
  final int children;
  final int rooms;
  final Function(int) onAdultsChanged;
  final Function(int) onChildrenChanged;
  final Function(int) onRoomsChanged;
  final int maxGuests;
  final int maxRooms;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'Guests & Rooms',
          style: Theme.of(context).textTheme.titleMedium?.copyWith(
            fontWeight: FontWeight.w600,
            color: AppColors.textPrimary,
          ),
        ),
        const SizedBox(height: 12),
        Container(
          padding: const EdgeInsets.all(16),
          decoration: BoxDecoration(
            border: Border.all(color: AppColors.border),
            borderRadius: BorderRadius.circular(12),
            color: Colors.white,
          ),
          child: Column(
            children: [
              // Adults
              _buildGuestRow(
                context,
                icon: Icons.person,
                title: 'Adults',
                subtitle: 'Ages 13 or above',
                count: adults,
                onDecrease: adults > 1 ? () => onAdultsChanged(adults - 1) : null,
                onIncrease: adults < maxGuests ? () => onAdultsChanged(adults + 1) : null,
              ),
              
              const Divider(height: 24),
              
              // Children
              _buildGuestRow(
                context,
                icon: Icons.child_care,
                title: 'Children',
                subtitle: 'Ages 2-12',
                count: children,
                onDecrease: children > 0 ? () => onChildrenChanged(children - 1) : null,
                onIncrease: (adults + children) < maxGuests ? () => onChildrenChanged(children + 1) : null,
              ),
              
              const Divider(height: 24),
              
              // Rooms
              _buildGuestRow(
                context,
                icon: Icons.hotel,
                title: 'Rooms',
                subtitle: 'Number of rooms needed',
                count: rooms,
                onDecrease: rooms > 1 ? () => onRoomsChanged(rooms - 1) : null,
                onIncrease: rooms < maxRooms ? () => onRoomsChanged(rooms + 1) : null,
              ),
            ],
          ),
        ),
        
        const SizedBox(height: 12),
        
        // Summary
        Container(
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: AppColors.primary.withOpacity(0.1),
            borderRadius: BorderRadius.circular(8),
          ),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Icon(
                Icons.people,
                size: 16,
                color: AppColors.primary,
              ),
              const SizedBox(width: 8),
              Text(
                _buildSummaryText(),
                style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                  color: AppColors.primary,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildGuestRow(
    BuildContext context, {
    required IconData icon,
    required String title,
    required String subtitle,
    required int count,
    VoidCallback? onDecrease,
    VoidCallback? onIncrease,
  }) {
    return Row(
      children: [
        Container(
          padding: const EdgeInsets.all(8),
          decoration: BoxDecoration(
            color: AppColors.primary.withOpacity(0.1),
            borderRadius: BorderRadius.circular(8),
          ),
          child: Icon(
            icon,
            color: AppColors.primary,
            size: 20,
          ),
        ),
        
        const SizedBox(width: 12),
        
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                title,
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.w500,
                ),
              ),
              Text(
                subtitle,
                style: Theme.of(context).textTheme.bodySmall?.copyWith(
                  color: AppColors.textSecondary,
                ),
              ),
            ],
          ),
        ),
        
        // Counter Controls
        Row(
          children: [
            GestureDetector(
              onTap: onDecrease,
              child: Container(
                width: 36,
                height: 36,
                decoration: BoxDecoration(
                  border: Border.all(
                    color: onDecrease != null ? AppColors.primary : AppColors.border,
                  ),
                  borderRadius: BorderRadius.circular(8),
                ),
                child: Icon(
                  Icons.remove,
                  color: onDecrease != null ? AppColors.primary : AppColors.textSecondary,
                  size: 18,
                ),
              ),
            ),
            
            Container(
              width: 50,
              alignment: Alignment.center,
              child: Text(
                count.toString(),
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
            
            GestureDetector(
              onTap: onIncrease,
              child: Container(
                width: 36,
                height: 36,
                decoration: BoxDecoration(
                  border: Border.all(
                    color: onIncrease != null ? AppColors.primary : AppColors.border,
                  ),
                  borderRadius: BorderRadius.circular(8),
                ),
                child: Icon(
                  Icons.add,
                  color: onIncrease != null ? AppColors.primary : AppColors.textSecondary,
                  size: 18,
                ),
              ),
            ),
          ],
        ),
      ],
    );
  }

  String _buildSummaryText() {
    final totalGuests = adults + children;
    final guestText = totalGuests == 1 ? 'guest' : 'guests';
    final roomText = rooms == 1 ? 'room' : 'rooms';
    
    return '$totalGuests $guestText, $rooms $roomText';
  }
}
