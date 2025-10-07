import 'package:flutter/material.dart';
import '../../core/constants/app_colors.dart';

class CustomErrorWidget extends StatelessWidget {

  const CustomErrorWidget({
    super.key,
    this.title,
    this.message,
    this.actionText,
    this.onAction,
    this.icon,
    this.showRetryButton = true,
  });

  // Factory constructors for common error types
  factory CustomErrorWidget.network({
    VoidCallback? onRetry,
  }) {
    return CustomErrorWidget(
      title: 'Connection Error',
      message: 'Please check your internet connection and try again.',
      actionText: 'Retry',
      onAction: onRetry,
      icon: Icons.wifi_off,
    );
  }

  factory CustomErrorWidget.server({
    VoidCallback? onRetry,
  }) {
    return CustomErrorWidget(
      title: 'Server Error',
      message: 'Something went wrong on our end. Please try again later.',
      actionText: 'Retry',
      onAction: onRetry,
      icon: Icons.error_outline,
    );
  }

  factory CustomErrorWidget.notFound({
    String? itemName,
    VoidCallback? onGoBack,
  }) {
    return CustomErrorWidget(
      title: '${itemName ?? 'Content'} Not Found',
      message: 'The ${itemName?.toLowerCase() ?? 'content'} you\'re looking for doesn\'t exist or has been moved.',
      actionText: 'Go Back',
      onAction: onGoBack,
      icon: Icons.search_off,
      showRetryButton: false,
    );
  }

  factory CustomErrorWidget.unauthorized({
    VoidCallback? onLogin,
  }) {
    return CustomErrorWidget(
      title: 'Access Denied',
      message: 'You need to log in to access this content.',
      actionText: 'Login',
      onAction: onLogin,
      icon: Icons.lock_outline,
      showRetryButton: false,
    );
  }

  factory CustomErrorWidget.generic({
    String? message,
    VoidCallback? onRetry,
  }) {
    return CustomErrorWidget(
      title: 'Oops! Something went wrong',
      message: message ?? 'An unexpected error occurred. Please try again.',
      actionText: 'Retry',
      onAction: onRetry,
      icon: Icons.error_outline,
    );
  }
  final String? title;
  final String? message;
  final String? actionText;
  final VoidCallback? onAction;
  final IconData? icon;
  final bool showRetryButton;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            // Error Icon
            Container(
              width: 80,
              height: 80,
              decoration: BoxDecoration(
                color: AppColors.error.withOpacity(0.1),
                shape: BoxShape.circle,
              ),
              child: Icon(
                icon ?? Icons.error_outline,
                size: 40,
                color: AppColors.error,
              ),
            ),
            
            const SizedBox(height: 24),
            
            // Error Title
            Text(
              title ?? 'Error',
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                fontWeight: FontWeight.bold,
                color: AppColors.textPrimary,
              ),
              textAlign: TextAlign.center,
            ),
            
            const SizedBox(height: 12),
            
            // Error Message
            Text(
              message ?? 'Something went wrong. Please try again.',
              style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                color: AppColors.textSecondary,
              ),
              textAlign: TextAlign.center,
            ),
            
            const SizedBox(height: 32),
            
            // Action Button
            if (showRetryButton && onAction != null)
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: onAction,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: AppColors.primary,
                    foregroundColor: Colors.white,
                    padding: const EdgeInsets.symmetric(vertical: 16),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                  ),
                  child: Text(
                    actionText ?? 'Retry',
                    style: const TextStyle(
                      fontSize: 16,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}

// Compact error widget for smaller spaces
class CompactErrorWidget extends StatelessWidget {

  const CompactErrorWidget({
    super.key,
    required this.message,
    this.onRetry,
    this.icon,
  });
  final String message;
  final VoidCallback? onRetry;
  final IconData? icon;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(
            icon ?? Icons.error_outline,
            size: 32,
            color: AppColors.error,
          ),
          const SizedBox(height: 8),
          Text(
            message,
            style: Theme.of(context).textTheme.bodyMedium?.copyWith(
              color: AppColors.textSecondary,
            ),
            textAlign: TextAlign.center,
          ),
          if (onRetry != null) ...[
            const SizedBox(height: 12),
            TextButton(
              onPressed: onRetry,
              child: const Text('Retry'),
            ),
          ],
        ],
      ),
    );
  }
}

// Error banner for inline errors
class ErrorBanner extends StatelessWidget {

  const ErrorBanner({
    super.key,
    required this.message,
    this.onDismiss,
    this.onAction,
    this.actionText,
  });
  final String message;
  final VoidCallback? onDismiss;
  final VoidCallback? onAction;
  final String? actionText;

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.all(16),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: AppColors.error.withOpacity(0.1),
        border: Border.all(color: AppColors.error.withOpacity(0.3)),
        borderRadius: BorderRadius.circular(8),
      ),
      child: Row(
        children: [
          const Icon(
            Icons.error_outline,
            color: AppColors.error,
            size: 20,
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Text(
              message,
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                color: AppColors.error,
              ),
            ),
          ),
          if (onAction != null) ...[
            const SizedBox(width: 8),
            TextButton(
              onPressed: onAction,
              style: TextButton.styleFrom(
                foregroundColor: AppColors.error,
                padding: const EdgeInsets.symmetric(horizontal: 8),
              ),
              child: Text(actionText ?? 'Retry'),
            ),
          ],
          if (onDismiss != null)
            IconButton(
              onPressed: onDismiss,
              icon: const Icon(Icons.close),
              color: AppColors.error,
              iconSize: 18,
              padding: EdgeInsets.zero,
              constraints: const BoxConstraints(),
            ),
        ],
      ),
    );
  }
}
