// Base Exception Class
abstract class AppException implements Exception {
  
  const AppException(this.message, {this.code});
  final String message;
  final String? code;
  
  @override
  String toString() => 'AppException: $message';
}

// Server Exception
class ServerException extends AppException {
  const ServerException(super.message, {super.code});
  
  @override
  String toString() => 'ServerException: $message';
}

// Network Exception
class NetworkException extends AppException {
  const NetworkException(super.message, {super.code});
  
  @override
  String toString() => 'NetworkException: $message';
}

// Cache Exception
class CacheException extends AppException {
  const CacheException(super.message, {super.code});
  
  @override
  String toString() => 'CacheException: $message';
}

// Authentication Exception
class AuthenticationException extends AppException {
  const AuthenticationException(super.message, {super.code});
  
  @override
  String toString() => 'AuthenticationException: $message';
}

// Authorization Exception
class AuthorizationException extends AppException {
  const AuthorizationException(super.message, {super.code});
  
  @override
  String toString() => 'AuthorizationException: $message';
}

// Validation Exception
class ValidationException extends AppException {
  
  const ValidationException(
    super.message, {
    super.code,
    this.fieldErrors,
  });
  final Map<String, List<String>>? fieldErrors;
  
  @override
  String toString() => 'ValidationException: $message';
}

// Timeout Exception
class TimeoutException extends AppException {
  const TimeoutException(super.message, {super.code});
  
  @override
  String toString() => 'TimeoutException: $message';
}

// Not Found Exception
class NotFoundException extends AppException {
  const NotFoundException(super.message, {super.code});
  
  @override
  String toString() => 'NotFoundException: $message';
}

// Conflict Exception
class ConflictException extends AppException {
  const ConflictException(super.message, {super.code});
  
  @override
  String toString() => 'ConflictException: $message';
}

// Payment Exception
class PaymentException extends AppException {
  const PaymentException(super.message, {super.code});
  
  @override
  String toString() => 'PaymentException: $message';
}

// Location Exception
class LocationException extends AppException {
  const LocationException(super.message, {super.code});
  
  @override
  String toString() => 'LocationException: $message';
}

// Permission Exception
class PermissionException extends AppException {
  const PermissionException(super.message, {super.code});
  
  @override
  String toString() => 'PermissionException: $message';
}

// Storage Exception
class StorageException extends AppException {
  const StorageException(super.message, {super.code});
  
  @override
  String toString() => 'StorageException: $message';
}

// Format Exception
class FormatException extends AppException {
  const FormatException(super.message, {super.code});
  
  @override
  String toString() => 'FormatException: $message';
}

// Unknown Exception
class UnknownException extends AppException {
  const UnknownException(super.message, {super.code});
  
  @override
  String toString() => 'UnknownException: $message';
}
