import 'package:flutter/material.dart';
import '../../../../core/constants/app_colors.dart';

class SearchBarWidget extends StatelessWidget {
  final String? hint;
  final VoidCallback? onTap;
  final bool enabled;
  final Widget? leadingIcon;
  final Widget? trailingIcon;

  const SearchBarWidget({
    super.key,
    this.hint,
    this.onTap,
    this.enabled = true,
    this.leadingIcon,
    this.trailingIcon,
  });

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: enabled ? onTap : null,
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        decoration: BoxDecoration(
          color: AppColors.greyLight.withOpacity(0.1),
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: AppColors.border),
        ),
        child: Row(
          children: [
            leadingIcon ?? const Icon(Icons.search, color: AppColors.textSecondary),
            const SizedBox(width: 12),
            Expanded(
              child: Text(
                hint ?? 'Search hotels, destinations...',
                style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                  color: AppColors.textSecondary,
                ),
              ),
            ),
            if (trailingIcon != null) ...[
              const SizedBox(width: 12),
              trailingIcon!,
            ] else
              const Icon(Icons.tune, color: AppColors.textSecondary),
          ],
        ),
      ),
    );
  }
}
