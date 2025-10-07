import 'package:flutter/material.dart';
import '../../../../core/constants/app_colors.dart';
import '../../../../core/utils/formatters.dart';
import '../../../../data/models/booking_model.dart';

class BookingCard extends StatelessWidget {

  const BookingCard({
    super.key,
    required this.booking,
    this.onTap,
    this.onCancel,
    this.showCancelButton = true,
  });
  final BookingModel booking;
  final VoidCallback? onTap;
  final VoidCallback? onCancel;
  final bool showCancelButton;

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(12),
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Header with booking number and status
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    'Booking #${booking.bookingNumber}',
                    style: Theme.of(context).textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  _buildStatusChip(booking.status),
                ],
              ),
              
              const SizedBox(height: 12),
              
              // Hotel name
              if (booking.hotel != null)
                Text(
                  booking.hotel!.name,
                  style: Theme.of(context).textTheme.titleLarge?.copyWith(
                    fontWeight: FontWeight.bold,
                  ),
                ),
              
              const SizedBox(height: 8),
              
              // Location
              if (booking.hotel != null)
                Row(
                  children: [
                    const Icon(
                      Icons.location_on,
                      size: 16,
                      color: AppColors.textSecondary,
                    ),
                    const SizedBox(width: 4),
                    Text(
                      '${booking.hotel!.city}, ${booking.hotel!.country}',
                      style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                        color: AppColors.textSecondary,
                      ),
                    ),
                  ],
                ),
              
              const SizedBox(height: 12),
              
              // Dates and guests info
              Row(
                children: [
                  Expanded(
                    child: _buildInfoItem(
                      context,
                      Icons.calendar_today,
                      'Check-in',
                      Formatters.formatDisplayDate(booking.checkInDate),
                    ),
                  ),
                  Expanded(
                    child: _buildInfoItem(
                      context,
                      Icons.calendar_today,
                      'Check-out',
                      Formatters.formatDisplayDate(booking.checkOutDate),
                    ),
                  ),
                ],
              ),
              
              const SizedBox(height: 12),
              
              Row(
                children: [
                  Expanded(
                    child: _buildInfoItem(
                      context,
                      Icons.people,
                      'Guests',
                      '${booking.numGuests} guest${booking.numGuests > 1 ? 's' : ''}',
                    ),
                  ),
                  Expanded(
                    child: _buildInfoItem(
                      context,
                      Icons.hotel,
                      'Rooms',
                      '${booking.numRooms} room${booking.numRooms > 1 ? 's' : ''}',
                    ),
                  ),
                ],
              ),
              
              const SizedBox(height: 12),
              
              // Total amount and nights
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    '${booking.numberOfNights} night${booking.numberOfNights > 1 ? 's' : ''}',
                    style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                      color: AppColors.textSecondary,
                    ),
                  ),
                  Text(
                    Formatters.formatCurrency(booking.totalAmount),
                    style: Theme.of(context).textTheme.titleLarge?.copyWith(
                      fontWeight: FontWeight.bold,
                      color: AppColors.primary,
                    ),
                  ),
                ],
              ),
              
              // Action buttons
              if (showCancelButton && booking.canCancel && onCancel != null) ...[
                const SizedBox(height: 16),
                Row(
                  children: [
                    Expanded(
                      child: OutlinedButton(
                        onPressed: onCancel,
                        style: OutlinedButton.styleFrom(
                          foregroundColor: AppColors.error,
                          side: const BorderSide(color: AppColors.error),
                        ),
                        child: const Text('Cancel Booking'),
                      ),
                    ),
                  ],
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildStatusChip(BookingStatus status) {
    Color backgroundColor;
    Color textColor;
    
    switch (status) {
      case BookingStatus.confirmed:
        backgroundColor = AppColors.success;
        textColor = Colors.white;
        break;
      case BookingStatus.pending:
        backgroundColor = AppColors.warning;
        textColor = Colors.white;
        break;
      case BookingStatus.cancelled:
        backgroundColor = AppColors.error;
        textColor = Colors.white;
        break;
      case BookingStatus.completed:
        backgroundColor = AppColors.primary;
        textColor = Colors.white;
        break;
    }
    
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
      decoration: BoxDecoration(
        color: backgroundColor,
        borderRadius: BorderRadius.circular(12),
      ),
      child: Text(
        booking.statusText,
        style: TextStyle(
          color: textColor,
          fontSize: 12,
          fontWeight: FontWeight.bold,
        ),
      ),
    );
  }

  Widget _buildInfoItem(
    BuildContext context,
    IconData icon,
    String label,
    String value,
  ) {
    return Row(
      children: [
        Icon(
          icon,
          size: 16,
          color: AppColors.textSecondary,
        ),
        const SizedBox(width: 8),
        Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              label,
              style: Theme.of(context).textTheme.bodySmall?.copyWith(
                color: AppColors.textSecondary,
              ),
            ),
            Text(
              value,
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                fontWeight: FontWeight.w500,
              ),
            ),
          ],
        ),
      ],
    );
  }
}
