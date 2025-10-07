import 'package:equatable/equatable.dart';

// Base Failure Class
abstract class Failure extends Equatable {
  
  const Failure(this.message, {this.code});
  final String message;
  final String? code;
  
  @override
  List<Object?> get props => [message, code];
  
  @override
  String toString() => 'Failure: $message';
}

// Server Failure
class ServerFailure extends Failure {
  const ServerFailure(super.message, {super.code});
  
  @override
  String toString() => 'ServerFailure: $message';
}

// Network Failure
class NetworkFailure extends Failure {
  const NetworkFailure(super.message, {super.code});
  
  @override
  String toString() => 'NetworkFailure: $message';
}

// Cache Failure
class CacheFailure extends Failure {
  const CacheFailure(super.message, {super.code});
  
  @override
  String toString() => 'CacheFailure: $message';
}

// Authentication Failure
class AuthenticationFailure extends Failure {
  const AuthenticationFailure(super.message, {super.code});
  
  @override
  String toString() => 'AuthenticationFailure: $message';
}

// Authorization Failure
class AuthorizationFailure extends Failure {
  const AuthorizationFailure(super.message, {super.code});
  
  @override
  String toString() => 'AuthorizationFailure: $message';
}

// Validation Failure
class ValidationFailure extends Failure {
  
  const ValidationFailure(
    super.message, {
    super.code,
    this.fieldErrors,
  });
  final Map<String, List<String>>? fieldErrors;
  
  @override
  List<Object?> get props => [message, code, fieldErrors];
  
  @override
  String toString() => 'ValidationFailure: $message';
}

// Timeout Failure
class TimeoutFailure extends Failure {
  const TimeoutFailure(super.message, {super.code});
  
  @override
  String toString() => 'TimeoutFailure: $message';
}

// Not Found Failure
class NotFoundFailure extends Failure {
  const NotFoundFailure(super.message, {super.code});
  
  @override
  String toString() => 'NotFoundFailure: $message';
}

// Conflict Failure
class ConflictFailure extends Failure {
  const ConflictFailure(super.message, {super.code});
  
  @override
  String toString() => 'ConflictFailure: $message';
}

// Payment Failure
class PaymentFailure extends Failure {
  const PaymentFailure(super.message, {super.code});
  
  @override
  String toString() => 'PaymentFailure: $message';
}

// Location Failure
class LocationFailure extends Failure {
  const LocationFailure(super.message, {super.code});
  
  @override
  String toString() => 'LocationFailure: $message';
}

// Permission Failure
class PermissionFailure extends Failure {
  const PermissionFailure(super.message, {super.code});
  
  @override
  String toString() => 'PermissionFailure: $message';
}

// Storage Failure
class StorageFailure extends Failure {
  const StorageFailure(super.message, {super.code});
  
  @override
  String toString() => 'StorageFailure: $message';
}

// Format Failure
class FormatFailure extends Failure {
  const FormatFailure(super.message, {super.code});
  
  @override
  String toString() => 'FormatFailure: $message';
}

// Unknown Failure
class UnknownFailure extends Failure {
  const UnknownFailure(super.message, {super.code});
  
  @override
  String toString() => 'UnknownFailure: $message';
}
