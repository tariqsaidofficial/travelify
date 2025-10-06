import '../entities/booking_entity.dart';

abstract class BookingRepositoryInterface {
  Future<List<BookingEntity>> getUserBookings(String userId);

  Future<BookingEntity> getBookingById(String bookingId);

  Future<BookingEntity> createBooking({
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
  });

  Future<BookingEntity> updateBooking(
    String bookingId,
    Map<String, dynamic> updates,
  );

  Future<void> cancelBooking(String bookingId);

  Future<List<BookingEntity>> getBookingHistory(
    String userId, {
    int page = 1,
    int limit = 20,
  });

  Future<List<BookingEntity>> getUpcomingBookings(String userId);

  Future<List<BookingEntity>> getPastBookings(String userId);

  Future<BookingEntity> checkInBooking(String bookingId);

  Future<BookingEntity> checkOutBooking(String bookingId);

  Future<double> calculateBookingTotal({
    required String roomTypeId,
    required DateTime checkInDate,
    required DateTime checkOutDate,
    required int rooms,
  });
}
