import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/errors/exceptions.dart';
import '../models/booking_model.dart';
import '../services/api_service.dart';

abstract class BookingRepository {
  Future<List<BookingModel>> getUserBookings(String userId);
  Future<BookingModel> getBookingById(String bookingId);
  Future<BookingModel> createBooking(Map<String, dynamic> bookingData);
  Future<BookingModel> updateBooking(String bookingId, Map<String, dynamic> updates);
  Future<void> cancelBooking(String bookingId);
  Future<List<BookingModel>> getBookingHistory(String userId, {int page = 1, int limit = 20});
}

class BookingRepositoryImpl implements BookingRepository {

  BookingRepositoryImpl(this._apiService);
  final ApiService _apiService;

  @override
  Future<List<BookingModel>> getUserBookings(String userId) async {
    try {
      final response = await _apiService.get('/bookings/user/$userId/');
      final List<dynamic> bookingsJson = response.data['results'];
      return bookingsJson.map((json) => BookingModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to fetch user bookings: ${e.toString()}');
    }
  }

  @override
  Future<BookingModel> getBookingById(String bookingId) async {
    try {
      final response = await _apiService.get('/bookings/$bookingId/');
      return BookingModel.fromJson(response.data);
    } catch (e) {
      throw ServerException('Failed to fetch booking: ${e.toString()}');
    }
  }

  @override
  Future<BookingModel> createBooking(Map<String, dynamic> bookingData) async {
    try {
      final response = await _apiService.post('/bookings/', data: bookingData);
      return BookingModel.fromJson(response.data);
    } catch (e) {
      throw ServerException('Failed to create booking: ${e.toString()}');
    }
  }

  @override
  Future<BookingModel> updateBooking(String bookingId, Map<String, dynamic> updates) async {
    try {
      final response = await _apiService.patch('/bookings/$bookingId/', data: updates);
      return BookingModel.fromJson(response.data);
    } catch (e) {
      throw ServerException('Failed to update booking: ${e.toString()}');
    }
  }

  @override
  Future<void> cancelBooking(String bookingId) async {
    try {
      await _apiService.patch('/bookings/$bookingId/cancel/');
    } catch (e) {
      throw ServerException('Failed to cancel booking: ${e.toString()}');
    }
  }

  @override
  Future<List<BookingModel>> getBookingHistory(String userId, {int page = 1, int limit = 20}) async {
    try {
      final response = await _apiService.get(
        '/bookings/user/$userId/history/',
        queryParameters: {
          'page': page,
          'limit': limit,
        },
      );
      final List<dynamic> bookingsJson = response.data['results'];
      return bookingsJson.map((json) => BookingModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to fetch booking history: ${e.toString()}');
    }
  }
}

// Provider
final bookingRepositoryProvider = Provider<BookingRepository>((ref) {
  final apiService = ref.read(apiServiceProvider);
  return BookingRepositoryImpl(apiService);
});
