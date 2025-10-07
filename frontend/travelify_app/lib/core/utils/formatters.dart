import 'package:intl/intl.dart';

class Formatters {
  // Date formatters
  static final DateFormat _dateFormat = DateFormat('yyyy-MM-dd');
  static final DateFormat _displayDateFormat = DateFormat('MMM dd, yyyy');
  static final DateFormat _timeFormat = DateFormat('HH:mm');
  static final DateFormat _dateTimeFormat = DateFormat('MMM dd, yyyy HH:mm');
  static final DateFormat _shortDateFormat = DateFormat('dd/MM/yyyy');
  
  // Currency formatters
  static final NumberFormat _currencyFormat = NumberFormat.currency(
    symbol: r'$',
    decimalDigits: 2,
  );
  
  static final NumberFormat _priceFormat = NumberFormat.currency(
    symbol: '',
    decimalDigits: 2,
  );
  
  // Number formatters
  static final NumberFormat _numberFormat = NumberFormat('#,##0');
  static final NumberFormat _decimalFormat = NumberFormat('#,##0.00');
  static final NumberFormat _percentFormat = NumberFormat.percentPattern();
  
  // Date formatting methods
  static String formatDate(DateTime date) {
    return _dateFormat.format(date);
  }
  
  static String formatDisplayDate(DateTime date) {
    return _displayDateFormat.format(date);
  }
  
  static String formatTime(DateTime time) {
    return _timeFormat.format(time);
  }
  
  static String formatDateTime(DateTime dateTime) {
    return _dateTimeFormat.format(dateTime);
  }
  
  static String formatShortDate(DateTime date) {
    return _shortDateFormat.format(date);
  }
  
  static String formatRelativeDate(DateTime date) {
    final now = DateTime.now();
    final difference = now.difference(date);
    
    if (difference.inDays == 0) {
      if (difference.inHours == 0) {
        if (difference.inMinutes == 0) {
          return 'Just now';
        }
        return '${difference.inMinutes}m ago';
      }
      return '${difference.inHours}h ago';
    } else if (difference.inDays == 1) {
      return 'Yesterday';
    } else if (difference.inDays < 7) {
      return '${difference.inDays}d ago';
    } else if (difference.inDays < 30) {
      final weeks = (difference.inDays / 7).floor();
      return '${weeks}w ago';
    } else if (difference.inDays < 365) {
      final months = (difference.inDays / 30).floor();
      return '${months}mo ago';
    } else {
      final years = (difference.inDays / 365).floor();
      return '${years}y ago';
    }
  }
  
  static String formatDateRange(DateTime startDate, DateTime endDate) {
    if (startDate.year == endDate.year && startDate.month == endDate.month) {
      return '${DateFormat('MMM dd').format(startDate)} - ${DateFormat('dd, yyyy').format(endDate)}';
    } else if (startDate.year == endDate.year) {
      return '${DateFormat('MMM dd').format(startDate)} - ${DateFormat('MMM dd, yyyy').format(endDate)}';
    } else {
      return '${formatDisplayDate(startDate)} - ${formatDisplayDate(endDate)}';
    }
  }
  
  // Currency formatting methods
  static String formatCurrency(double amount, {String? symbol}) {
    if (symbol != null) {
      final formatter = NumberFormat.currency(symbol: symbol, decimalDigits: 2);
      return formatter.format(amount);
    }
    return _currencyFormat.format(amount);
  }
  
  static String formatPrice(double price) {
    return _priceFormat.format(price);
  }
  
  static String formatPriceWithCurrency(double price, String currency) {
    return '$currency ${formatPrice(price)}';
  }
  
  // Number formatting methods
  static String formatNumber(int number) {
    return _numberFormat.format(number);
  }
  
  static String formatDecimal(double number) {
    return _decimalFormat.format(number);
  }
  
  static String formatPercent(double value) {
    return _percentFormat.format(value / 100);
  }
  
  static String formatRating(double rating) {
    return rating.toStringAsFixed(1);
  }
  
  static String formatFileSize(int bytes) {
    if (bytes < 1024) return '$bytes B';
    if (bytes < 1024 * 1024) return '${(bytes / 1024).toStringAsFixed(1)} KB';
    if (bytes < 1024 * 1024 * 1024) return '${(bytes / (1024 * 1024)).toStringAsFixed(1)} MB';
    return '${(bytes / (1024 * 1024 * 1024)).toStringAsFixed(1)} GB';
  }
  
  // Phone number formatting
  static String formatPhoneNumber(String phoneNumber) {
    // Remove all non-digit characters
    final digitsOnly = phoneNumber.replaceAll(RegExp(r'\D'), '');
    
    if (digitsOnly.length == 10) {
      // US format: (123) 456-7890
      return '(${digitsOnly.substring(0, 3)}) ${digitsOnly.substring(3, 6)}-${digitsOnly.substring(6)}';
    } else if (digitsOnly.length == 11 && digitsOnly.startsWith('1')) {
      // US format with country code: +1 (123) 456-7890
      return '+1 (${digitsOnly.substring(1, 4)}) ${digitsOnly.substring(4, 7)}-${digitsOnly.substring(7)}';
    }
    
    // Default format with spaces every 3 digits
    return digitsOnly.replaceAllMapped(
      RegExp(r'(\d{3})(?=\d)'),
      (match) => '${match.group(1)} ',
    );
  }
  
  // Credit card formatting
  static String formatCreditCardNumber(String cardNumber) {
    // Remove all non-digit characters
    final digitsOnly = cardNumber.replaceAll(RegExp(r'\D'), '');
    
    // Add spaces every 4 digits
    return digitsOnly.replaceAllMapped(
      RegExp(r'(\d{4})(?=\d)'),
      (match) => '${match.group(1)} ',
    );
  }
  
  static String formatExpiryDate(String expiryDate) {
    // Remove all non-digit characters
    final digitsOnly = expiryDate.replaceAll(RegExp(r'\D'), '');
    
    if (digitsOnly.length >= 2) {
      final month = digitsOnly.substring(0, 2);
      final year = digitsOnly.length > 2 ? digitsOnly.substring(2, 4) : '';
      return year.isEmpty ? month : '$month/$year';
    }
    
    return digitsOnly;
  }
  
  // Duration formatting
  static String formatDuration(Duration duration) {
    if (duration.inDays > 0) {
      return '${duration.inDays}d ${duration.inHours % 24}h';
    } else if (duration.inHours > 0) {
      return '${duration.inHours}h ${duration.inMinutes % 60}m';
    } else if (duration.inMinutes > 0) {
      return '${duration.inMinutes}m';
    } else {
      return '${duration.inSeconds}s';
    }
  }
  
  // Distance formatting
  static String formatDistance(double distanceInMeters) {
    if (distanceInMeters < 1000) {
      return '${distanceInMeters.toInt()}m';
    } else {
      return '${(distanceInMeters / 1000).toStringAsFixed(1)}km';
    }
  }
  
  // Capitalize first letter
  static String capitalize(String text) {
    if (text.isEmpty) return text;
    return text[0].toUpperCase() + text.substring(1).toLowerCase();
  }
  
  // Title case
  static String toTitleCase(String text) {
    return text.split(' ').map(capitalize).join(' ');
  }
  
  // Truncate text
  static String truncate(String text, int maxLength, {String suffix = '...'}) {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength - suffix.length) + suffix;
  }
  
  // Parse methods
  static DateTime? parseDate(String? dateString) {
    if (dateString == null || dateString.isEmpty) return null;
    try {
      return DateTime.parse(dateString);
    } catch (e) {
      return null;
    }
  }
  
  static double? parseDouble(String? value) {
    if (value == null || value.isEmpty) return null;
    return double.tryParse(value);
  }
  
  static int? parseInt(String? value) {
    if (value == null || value.isEmpty) return null;
    return int.tryParse(value);
  }
}
