import '../entities/booking_entity.dart';
import '../repositories/booking_repository_interface.dart';

class GetUserBookingsUseCase {

  GetUserBookingsUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<List<BookingEntity>> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.getUserBookings(userId);
  }
}

class CreateBookingUseCase {

  CreateBookingUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<BookingEntity> call({
    required String userId,
    required String hotelId,
    required String roomTypeId,
    required DateTime checkInDate,
    required DateTime checkOutDate,
    required int adults,
    required int children,
    required int rooms,
    required double totalAmount,
    String? specialRequests,
    Map<String, dynamic>? guestDetails,
  }) async {
    // Validation
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    if (hotelId.trim().isEmpty) {
      throw ArgumentError('Hotel ID cannot be empty');
    }
    if (roomTypeId.trim().isEmpty) {
      throw ArgumentError('Room type ID cannot be empty');
    }
    if (checkOutDate.isBefore(checkInDate) || checkOutDate.isAtSameMomentAs(checkInDate)) {
      throw ArgumentError('Check-out date must be after check-in date');
    }
    if (adults <= 0) {
      throw ArgumentError('Number of adults must be positive');
    }
    if (children < 0) {
      throw ArgumentError('Number of children cannot be negative');
    }
    if (rooms <= 0) {
      throw ArgumentError('Number of rooms must be positive');
    }
    if (totalAmount <= 0) {
      throw ArgumentError('Total amount must be positive');
    }

    return repository.createBooking(
      userId: userId,
      hotelId: hotelId,
      roomTypeId: roomTypeId,
      checkInDate: checkInDate,
      checkOutDate: checkOutDate,
      adults: adults,
      children: children,
      rooms: rooms,
      totalAmount: totalAmount,
      specialRequests: specialRequests,
      guestDetails: guestDetails,
    );
  }
}

class GetBookingByIdUseCase {

  GetBookingByIdUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<BookingEntity> call(String bookingId) async {
    if (bookingId.trim().isEmpty) {
      throw ArgumentError('Booking ID cannot be empty');
    }
    return repository.getBookingById(bookingId);
  }
}

class CancelBookingUseCase {

  CancelBookingUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<void> call(String bookingId) async {
    if (bookingId.trim().isEmpty) {
      throw ArgumentError('Booking ID cannot be empty');
    }
    
    // Get booking to check if it can be cancelled
    final booking = await repository.getBookingById(bookingId);
    if (!booking.canCancel) {
      throw StateError('Booking cannot be cancelled');
    }
    
    return repository.cancelBooking(bookingId);
  }
}

class GetBookingHistoryUseCase {

  GetBookingHistoryUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<List<BookingEntity>> call(
    String userId, {
    int page = 1,
    int limit = 20,
  }) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.getBookingHistory(
      userId,
      page: page,
      limit: limit,
    );
  }
}

class GetUpcomingBookingsUseCase {

  GetUpcomingBookingsUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<List<BookingEntity>> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.getUpcomingBookings(userId);
  }
}

class GetPastBookingsUseCase {

  GetPastBookingsUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<List<BookingEntity>> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.getPastBookings(userId);
  }
}

class CheckInBookingUseCase {

  CheckInBookingUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<BookingEntity> call(String bookingId) async {
    if (bookingId.trim().isEmpty) {
      throw ArgumentError('Booking ID cannot be empty');
    }
    
    // Get booking to check if it can be checked in
    final booking = await repository.getBookingById(bookingId);
    if (booking.status != 'confirmed') {
      throw StateError('Only confirmed bookings can be checked in');
    }
    
    final now = DateTime.now();
    if (now.isBefore(booking.checkInDate.subtract(const Duration(hours: 3)))) {
      throw StateError('Check-in is not available yet');
    }
    
    return repository.checkInBooking(bookingId);
  }
}

class CheckOutBookingUseCase {

  CheckOutBookingUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<BookingEntity> call(String bookingId) async {
    if (bookingId.trim().isEmpty) {
      throw ArgumentError('Booking ID cannot be empty');
    }
    
    // Get booking to check if it can be checked out
    final booking = await repository.getBookingById(bookingId);
    if (booking.status != 'checked_in') {
      throw StateError('Only checked-in bookings can be checked out');
    }
    
    return repository.checkOutBooking(bookingId);
  }
}

class CalculateBookingTotalUseCase {

  CalculateBookingTotalUseCase(this.repository);
  final BookingRepositoryInterface repository;

  Future<double> call({
    required String roomTypeId,
    required DateTime checkInDate,
    required DateTime checkOutDate,
    required int rooms,
  }) async {
    if (roomTypeId.trim().isEmpty) {
      throw ArgumentError('Room type ID cannot be empty');
    }
    if (checkOutDate.isBefore(checkInDate) || checkOutDate.isAtSameMomentAs(checkInDate)) {
      throw ArgumentError('Check-out date must be after check-in date');
    }
    if (rooms <= 0) {
      throw ArgumentError('Number of rooms must be positive');
    }

    return repository.calculateBookingTotal(
      roomTypeId: roomTypeId,
      checkInDate: checkInDate,
      checkOutDate: checkOutDate,
      rooms: rooms,
    );
  }
}
