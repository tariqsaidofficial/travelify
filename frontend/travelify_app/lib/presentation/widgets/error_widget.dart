import 'package:flutter/material.dart';
import '../../core/constants/app_colors.dart';
import '../../core/constants/app_strings.dart';

enum ErrorType {
  network,
  server,
  notFound,
  authentication,
  validation,
  timeout,
  unknown,
}

class CustomErrorWidget extends StatelessWidget {
  final String? message;
  final ErrorType type;
  final VoidCallback? onRetry;
  final VoidCallback? onGoBack;
  final bool showRetryButton;
  final bool showBackButton;
  final IconData? customIcon;
  final Color? iconColor;
  final double iconSize;

  const CustomErrorWidget({
    super.key,
    this.message,
    this.type = ErrorType.unknown,
    this.onRetry,
    this.onGoBack,
    this.showRetryButton = true,
    this.showBackButton = false,
    this.customIcon,
    this.iconColor,
    this.iconSize = 64,
  });

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24.0),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            // Error Icon
            Icon(
              customIcon ?? _getIconForType(),
              size: iconSize,
              color: iconColor ?? _getColorForType(),
            ),
            
            const SizedBox(height: 24),
            
            // Error Title
            Text(
              _getTitleForType(),
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                fontWeight: FontWeight.bold,
                color: AppColors.textPrimary,
              ),
              textAlign: TextAlign.center,
            ),
            
            const SizedBox(height: 16),
            
            // Error Message
            Text(
              message ?? _getDefaultMessageForType(),
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                color: AppColors.textSecondary,
              ),
              textAlign: TextAlign.center,
            ),
            
            const SizedBox(height: 32),
            
            // Action Buttons
            _buildActionButtons(context),
          ],
        ),
      ),
    );
  }

  Widget _buildActionButtons(BuildContext context) {
    return Column(
      children: [
        // Retry Button
        if (showRetryButton && onRetry != null)
          SizedBox(
            width: double.infinity,
            child: ElevatedButton.icon(
              onPressed: onRetry,
              icon: const Icon(Icons.refresh),
              label: const Text(AppStrings.retry),
              style: ElevatedButton.styleFrom(
                backgroundColor: AppColors.primary,
                foregroundColor: Colors.white,
                padding: const EdgeInsets.symmetric(vertical: 12),
              ),
            ),
          ),
        
        // Spacing between buttons
        if (showRetryButton && showBackButton && onRetry != null && onGoBack != null)
          const SizedBox(height: 12),
        
        // Back Button
        if (showBackButton && onGoBack != null)
          SizedBox(
            width: double.infinity,
            child: OutlinedButton.icon(
              onPressed: onGoBack,
              icon: const Icon(Icons.arrow_back),
              label: const Text(AppStrings.back),
              style: OutlinedButton.styleFrom(
                foregroundColor: AppColors.primary,
                padding: const EdgeInsets.symmetric(vertical: 12),
              ),
            ),
          ),
      ],
    );
  }

  IconData _getIconForType() {
    switch (type) {
      case ErrorType.network:
        return Icons.wifi_off;
      case ErrorType.server:
        return Icons.error_outline;
      case ErrorType.notFound:
        return Icons.search_off;
      case ErrorType.authentication:
        return Icons.lock_outline;
      case ErrorType.validation:
        return Icons.warning_amber;
      case ErrorType.timeout:
        return Icons.access_time;
      case ErrorType.unknown:
      default:
        return Icons.error_outline;
    }
  }

  Color _getColorForType() {
    switch (type) {
      case ErrorType.network:
        return AppColors.warning;
      case ErrorType.server:
        return AppColors.error;
      case ErrorType.notFound:
        return AppColors.textSecondary;
      case ErrorType.authentication:
        return AppColors.error;
      case ErrorType.validation:
        return AppColors.warning;
      case ErrorType.timeout:
        return AppColors.warning;
      case ErrorType.unknown:
      default:
        return AppColors.error;
    }
  }

  String _getTitleForType() {
    switch (type) {
      case ErrorType.network:
        return 'No Internet Connection';
      case ErrorType.server:
        return 'Server Error';
      case ErrorType.notFound:
        return 'Not Found';
      case ErrorType.authentication:
        return 'Authentication Required';
      case ErrorType.validation:
        return 'Validation Error';
      case ErrorType.timeout:
        return 'Request Timeout';
      case ErrorType.unknown:
      default:
        return 'Something Went Wrong';
    }
  }

  String _getDefaultMessageForType() {
    switch (type) {
      case ErrorType.network:
        return 'Please check your internet connection and try again.';
      case ErrorType.server:
        return 'We\'re experiencing technical difficulties. Please try again later.';
      case ErrorType.notFound:
        return 'The content you\'re looking for could not be found.';
      case ErrorType.authentication:
        return 'Please log in to continue.';
      case ErrorType.validation:
        return 'Please check your input and try again.';
      case ErrorType.timeout:
        return 'The request took too long to complete. Please try again.';
      case ErrorType.unknown:
      default:
        return 'An unexpected error occurred. Please try again.';
    }
  }
}

// Specialized error widgets
class NetworkErrorWidget extends StatelessWidget {
  final String? message;
  final VoidCallback? onRetry;

  const NetworkErrorWidget({
    super.key,
    this.message,
    this.onRetry,
  });

  @override
  Widget build(BuildContext context) {
    return CustomErrorWidget(
      type: ErrorType.network,
      message: message,
      onRetry: onRetry,
      showRetryButton: true,
    );
  }
}

class ServerErrorWidget extends StatelessWidget {
  final String? message;
  final VoidCallback? onRetry;

  const ServerErrorWidget({
    super.key,
    this.message,
    this.onRetry,
  });

  @override
  Widget build(BuildContext context) {
    return CustomErrorWidget(
      type: ErrorType.server,
      message: message,
      onRetry: onRetry,
      showRetryButton: true,
    );
  }
}

class NotFoundErrorWidget extends StatelessWidget {
  final String? message;
  final VoidCallback? onGoBack;

  const NotFoundErrorWidget({
    super.key,
    this.message,
    this.onGoBack,
  });

  @override
  Widget build(BuildContext context) {
    return CustomErrorWidget(
      type: ErrorType.notFound,
      message: message,
      onGoBack: onGoBack,
      showRetryButton: false,
      showBackButton: true,
    );
  }
}

class AuthenticationErrorWidget extends StatelessWidget {
  final String? message;
  final VoidCallback? onLogin;

  const AuthenticationErrorWidget({
    super.key,
    this.message,
    this.onLogin,
  });

  @override
  Widget build(BuildContext context) {
    return CustomErrorWidget(
      type: ErrorType.authentication,
      message: message,
      onRetry: onLogin,
      showRetryButton: true,
    );
  }
}

// Empty state widget
class EmptyStateWidget extends StatelessWidget {
  final String title;
  final String message;
  final IconData icon;
  final VoidCallback? onAction;
  final String? actionText;

  const EmptyStateWidget({
    super.key,
    required this.title,
    required this.message,
    this.icon = Icons.inbox_outlined,
    this.onAction,
    this.actionText,
  });

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24.0),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(
              icon,
              size: 64,
              color: AppColors.textSecondary,
            ),
            
            const SizedBox(height: 24),
            
            Text(
              title,
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                fontWeight: FontWeight.bold,
                color: AppColors.textPrimary,
              ),
              textAlign: TextAlign.center,
            ),
            
            const SizedBox(height: 16),
            
            Text(
              message,
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                color: AppColors.textSecondary,
              ),
              textAlign: TextAlign.center,
            ),
            
            if (onAction != null && actionText != null) ...[
              const SizedBox(height: 32),
              ElevatedButton(
                onPressed: onAction,
                child: Text(actionText!),
              ),
            ],
          ],
        ),
      ),
    );
  }
}

// Error boundary widget
class ErrorBoundary extends StatefulWidget {
  final Widget child;
  final Widget Function(FlutterErrorDetails)? errorWidgetBuilder;

  const ErrorBoundary({
    super.key,
    required this.child,
    this.errorWidgetBuilder,
  });

  @override
  State<ErrorBoundary> createState() => _ErrorBoundaryState();
}

class _ErrorBoundaryState extends State<ErrorBoundary> {
  FlutterErrorDetails? _errorDetails;

  @override
  void initState() {
    super.initState();
    
    // Set custom error widget builder
    ErrorWidget.builder = (FlutterErrorDetails details) {
      if (widget.errorWidgetBuilder != null) {
        return widget.errorWidgetBuilder!(details);
      }
      
      return CustomErrorWidget(
        type: ErrorType.unknown,
        message: 'A widget error occurred',
        onRetry: () {
          setState(() {
            _errorDetails = null;
          });
        },
      );
    };
  }

  @override
  Widget build(BuildContext context) {
    if (_errorDetails != null) {
      return widget.errorWidgetBuilder?.call(_errorDetails!) ??
          CustomErrorWidget(
            type: ErrorType.unknown,
            message: 'An error occurred in this widget',
            onRetry: () {
              setState(() {
                _errorDetails = null;
              });
            },
          );
    }

    return widget.child;
  }
}
