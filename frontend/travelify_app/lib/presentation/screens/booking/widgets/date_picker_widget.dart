import 'package:flutter/material.dart';
import '../../../../core/constants/app_colors.dart';
import '../../../../core/utils/formatters.dart';

class DatePickerWidget extends StatelessWidget {

  const DatePickerWidget({
    super.key,
    required this.label,
    this.selectedDate,
    required this.onTap,
    this.firstDate,
    this.lastDate,
    this.errorText,
  });
  final String label;
  final DateTime? selectedDate;
  final VoidCallback onTap;
  final DateTime? firstDate;
  final DateTime? lastDate;
  final String? errorText;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          label,
          style: Theme.of(context).textTheme.titleMedium?.copyWith(
            fontWeight: FontWeight.w600,
            color: AppColors.textPrimary,
          ),
        ),
        const SizedBox(height: 8),
        GestureDetector(
          onTap: onTap,
          child: Container(
            width: double.infinity,
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16),
            decoration: BoxDecoration(
              border: Border.all(
                color: errorText != null ? AppColors.error : AppColors.border,
              ),
              borderRadius: BorderRadius.circular(12),
              color: Colors.white,
            ),
            child: Row(
              children: [
                Icon(
                  Icons.calendar_today,
                  color: selectedDate != null ? AppColors.primary : AppColors.textSecondary,
                  size: 20,
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Text(
                    selectedDate != null
                        ? Formatters.formatDisplayDate(selectedDate!)
                        : 'Select $label',
                    style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                      color: selectedDate != null 
                          ? AppColors.textPrimary 
                          : AppColors.textSecondary,
                    ),
                  ),
                ),
                const Icon(
                  Icons.arrow_drop_down,
                  color: AppColors.textSecondary,
                ),
              ],
            ),
          ),
        ),
        if (errorText != null) ...[
          const SizedBox(height: 4),
          Text(
            errorText!,
            style: Theme.of(context).textTheme.bodySmall?.copyWith(
              color: AppColors.error,
            ),
          ),
        ],
      ],
    );
  }
}

class DateRangePickerWidget extends StatelessWidget {

  const DateRangePickerWidget({
    super.key,
    this.checkInDate,
    this.checkOutDate,
    required this.onCheckInChanged,
    required this.onCheckOutChanged,
    this.errorText,
  });
  final DateTime? checkInDate;
  final DateTime? checkOutDate;
  final Function(DateTime?) onCheckInChanged;
  final Function(DateTime?) onCheckOutChanged;
  final String? errorText;

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Row(
          children: [
            Expanded(
              child: DatePickerWidget(
                label: 'Check-in',
                selectedDate: checkInDate,
                onTap: () => _showDatePicker(
                  context,
                  checkInDate,
                  onCheckInChanged,
                  firstDate: DateTime.now(),
                  lastDate: DateTime.now().add(const Duration(days: 365)),
                ),
                errorText: errorText,
              ),
            ),
            const SizedBox(width: 16),
            Expanded(
              child: DatePickerWidget(
                label: 'Check-out',
                selectedDate: checkOutDate,
                onTap: () => _showDatePicker(
                  context,
                  checkOutDate,
                  onCheckOutChanged,
                  firstDate: checkInDate?.add(const Duration(days: 1)) ?? 
                             DateTime.now().add(const Duration(days: 1)),
                  lastDate: DateTime.now().add(const Duration(days: 365)),
                ),
                errorText: errorText,
              ),
            ),
          ],
        ),
        if (checkInDate != null && checkOutDate != null) ...[
          const SizedBox(height: 12),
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
                  Icons.nights_stay,
                  size: 16,
                  color: AppColors.primary,
                ),
                const SizedBox(width: 8),
                Text(
                  '${checkOutDate!.difference(checkInDate!).inDays} night${checkOutDate!.difference(checkInDate!).inDays > 1 ? 's' : ''}',
                  style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                    color: AppColors.primary,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ],
            ),
          ),
        ],
      ],
    );
  }

  Future<void> _showDatePicker(
    BuildContext context,
    DateTime? initialDate,
    Function(DateTime?) onDateChanged, {
    DateTime? firstDate,
    DateTime? lastDate,
  }) async {
    final selectedDate = await showDatePicker(
      context: context,
      initialDate: initialDate ?? DateTime.now(),
      firstDate: firstDate ?? DateTime.now(),
      lastDate: lastDate ?? DateTime.now().add(const Duration(days: 365)),
      builder: (context, child) {
        return Theme(
          data: Theme.of(context).copyWith(
            colorScheme: Theme.of(context).colorScheme.copyWith(
              primary: AppColors.primary,
            ),
          ),
          child: child!,
        );
      },
    );

    if (selectedDate != null) {
      onDateChanged(selectedDate);
    }
  }
}
