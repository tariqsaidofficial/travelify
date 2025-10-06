import 'package:dio/dio.dart';
import '../../core/network/api_client.dart';
import '../../core/constants/api_endpoints.dart';

class ApiService {
  final ApiClient _apiClient;

  ApiService({ApiClient? apiClient}) : _apiClient = apiClient ?? ApiClient.instance;

  // Auth Services
  Future<Response> login(String email, String password) async {
    return await _apiClient.post(
      ApiEndpoints.login,
      data: {
        'email': email,
        'password': password,
      },
    );
  }

  Future<Response> register(Map<String, dynamic> userData) async {
    return await _apiClient.post(
      ApiEndpoints.register,
      data: userData,
    );
  }

  Future<Response> logout() async {
    return await _apiClient.post(ApiEndpoints.logout);
  }

  Future<Response> refreshToken(String refreshToken) async {
    return await _apiClient.post(
      ApiEndpoints.refreshToken,
      data: {'refresh': refreshToken},
    );
  }

  Future<Response> forgotPassword(String email) async {
    return await _apiClient.post(
      ApiEndpoints.resetPassword,
      data: {'email': email},
    );
  }

  Future<Response> verifyEmail(String token) async {
    return await _apiClient.post(
      ApiEndpoints.verifyEmail,
      data: {'token': token},
    );
  }

  Future<Response> getCurrentUser() async {
    return await _apiClient.get(ApiEndpoints.profile);
  }

  Future<Response> updateProfile(Map<String, dynamic> userData) async {
    return await _apiClient.put(
      ApiEndpoints.profile,
      data: userData,
    );
  }

  // Hotel Services
  Future<Response> getHotels({Map<String, dynamic>? queryParams}) async {
    return await _apiClient.get(
      ApiEndpoints.hotels,
      queryParameters: queryParams,
    );
  }

  Future<Response> getHotelById(String hotelId) async {
    return await _apiClient.get(ApiEndpoints.getHotelDetails(hotelId));
  }

  Future<Response> getHotelRooms(String hotelId) async {
    return await _apiClient.get(ApiEndpoints.getHotelRooms(hotelId));
  }

  Future<Response> getHotelAvailability(
    String hotelId,
    Map<String, dynamic> params,
  ) async {
    return await _apiClient.get(
      ApiEndpoints.getHotelAvailability(hotelId),
      queryParameters: params,
    );
  }

  Future<Response> searchHotels(Map<String, dynamic> searchParams) async {
    return await _apiClient.get(
      ApiEndpoints.searchHotels,
      queryParameters: searchParams,
    );
  }

  Future<Response> addToFavorites(String hotelId) async {
    return await _apiClient.post(ApiEndpoints.getAddToFavorites(hotelId));
  }

  Future<Response> removeFromFavorites(String hotelId) async {
    return await _apiClient.delete(ApiEndpoints.getAddToFavorites(hotelId));
  }

  Future<Response> getFavoriteHotels() async {
    return await _apiClient.get(ApiEndpoints.favorites);
  }

  // Booking Services
  Future<Response> createBooking(Map<String, dynamic> bookingData) async {
    return await _apiClient.post(
      ApiEndpoints.bookings,
      data: bookingData,
    );
  }

  Future<Response> getBookings({Map<String, dynamic>? queryParams}) async {
    return await _apiClient.get(
      ApiEndpoints.bookings,
      queryParameters: queryParams,
    );
  }

  Future<Response> getBookingById(String bookingId) async {
    return await _apiClient.get(ApiEndpoints.getBookingDetails(bookingId));
  }

  Future<Response> cancelBooking(String bookingId) async {
    return await _apiClient.put(ApiEndpoints.getCancelBooking(bookingId));
  }

  Future<Response> getBookingHistory() async {
    return await _apiClient.get(ApiEndpoints.bookingHistory);
  }

  // Commerce Services
  Future<Response> getProducts({Map<String, dynamic>? queryParams}) async {
    return await _apiClient.get(
      ApiEndpoints.products,
      queryParameters: queryParams,
    );
  }

  Future<Response> getProductById(String productId) async {
    return await _apiClient.get(ApiEndpoints.getProductDetails(productId));
  }

  Future<Response> getCategories() async {
    return await _apiClient.get(ApiEndpoints.categories);
  }

  Future<Response> createOrder(Map<String, dynamic> orderData) async {
    return await _apiClient.post(
      ApiEndpoints.orders,
      data: orderData,
    );
  }

  Future<Response> getOrders({Map<String, dynamic>? queryParams}) async {
    return await _apiClient.get(
      ApiEndpoints.orders,
      queryParameters: queryParams,
    );
  }

  // Payment Services
  Future<Response> createPayment(Map<String, dynamic> paymentData) async {
    return await _apiClient.post(
      ApiEndpoints.createPayment,
      data: paymentData,
    );
  }

  Future<Response> confirmPayment(Map<String, dynamic> confirmationData) async {
    return await _apiClient.post(
      ApiEndpoints.confirmPayment,
      data: confirmationData,
    );
  }

  Future<Response> getPaymentStatus(String paymentId) async {
    return await _apiClient.get(ApiEndpoints.getPaymentStatus(paymentId));
  }

  Future<Response> refundPayment(Map<String, dynamic> refundData) async {
    return await _apiClient.post(
      ApiEndpoints.refundPayment,
      data: refundData,
    );
  }

  // Loyalty Services
  Future<Response> getLoyaltyPoints() async {
    return await _apiClient.get(ApiEndpoints.loyaltyPoints);
  }

  Future<Response> getLoyaltyHistory() async {
    return await _apiClient.get(ApiEndpoints.loyaltyHistory);
  }

  Future<Response> redeemPoints(Map<String, dynamic> redeemData) async {
    return await _apiClient.post(
      ApiEndpoints.redeemPoints,
      data: redeemData,
    );
  }

  // File Upload Service
  Future<Response> uploadFile(
    String endpoint,
    String filePath, {
    Map<String, dynamic>? data,
    ProgressCallback? onSendProgress,
  }) async {
    final formData = FormData.fromMap({
      'file': await MultipartFile.fromFile(filePath),
      if (data != null) ...data,
    });

    return await _apiClient.post(
      endpoint,
      data: formData,
      options: Options(
        headers: {'Content-Type': 'multipart/form-data'},
      ),
    );
  }

  // Generic HTTP Methods
  Future<Response> get(
    String endpoint, {
    Map<String, dynamic>? queryParameters,
    Options? options,
  }) async {
    return await _apiClient.get(
      endpoint,
      queryParameters: queryParameters,
      options: options,
    );
  }

  Future<Response> post(
    String endpoint, {
    dynamic data,
    Map<String, dynamic>? queryParameters,
    Options? options,
  }) async {
    return await _apiClient.post(
      endpoint,
      data: data,
      queryParameters: queryParameters,
      options: options,
    );
  }

  Future<Response> put(
    String endpoint, {
    dynamic data,
    Map<String, dynamic>? queryParameters,
    Options? options,
  }) async {
    return await _apiClient.put(
      endpoint,
      data: data,
      queryParameters: queryParameters,
      options: options,
    );
  }

  Future<Response> delete(
    String endpoint, {
    dynamic data,
    Map<String, dynamic>? queryParameters,
    Options? options,
  }) async {
    return await _apiClient.delete(
      endpoint,
      data: data,
      queryParameters: queryParameters,
      options: options,
    );
  }
}
