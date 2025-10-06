class ApiEndpoints {
  // Base URL - Updated to match Django backend
  static const String baseUrl = 'http://localhost:8000/api/v1';
  
  // Authentication Endpoints - Updated to match Django URLs
  static const String register = '/auth/register/';
  static const String login = '/auth/login/';
  static const String logout = '/auth/logout/';
  static const String refreshToken = '/auth/refresh/';
  static const String verifyEmail = '/auth/verify-email/';
  static const String resetPassword = '/auth/reset-password/';
  static const String resetPasswordConfirm = '/auth/reset-password/confirm/';
  static const String changePassword = '/auth/change-password/';
  static const String profile = '/auth/profile/';
  static const String userStats = '/auth/stats/';
  
  // Hotels Endpoints
  static const String hotels = '/hotels/';
  static const String hotelDetails = '/hotels/{id}/';
  static const String hotelRooms = '/hotels/{id}/rooms/';
  static const String hotelAvailability = '/hotels/{id}/availability/';
  static const String searchHotels = '/hotels/search/';
  static const String addToFavorites = '/hotels/{id}/favorite/';
  static const String favorites = '/hotels/favorites/';
  
  // Bookings Endpoints
  static const String bookings = '/bookings/';
  static const String bookingDetails = '/bookings/{id}/';
  static const String cancelBooking = '/bookings/{id}/cancel/';
  static const String bookingHistory = '/bookings/history/';
  
  // Commerce Endpoints
  static const String products = '/products/';
  static const String productDetails = '/products/{id}/';
  static const String categories = '/categories/';
  static const String orders = '/orders/';
  
  // Payments Endpoints
  static const String createPayment = '/payments/create/';
  static const String confirmPayment = '/payments/confirm/';
  static const String paymentStatus = '/payments/status/{id}/';
  static const String refundPayment = '/payments/refund/';
  
  // Loyalty Endpoints
  static const String loyaltyPoints = '/loyalty/points/';
  static const String loyaltyHistory = '/loyalty/history/';
  static const String redeemPoints = '/loyalty/redeem/';
  
  // Utility Methods
  static String getHotelDetails(String hotelId) {
    return hotelDetails.replaceAll('{id}', hotelId);
  }
  
  static String getHotelRooms(String hotelId) {
    return hotelRooms.replaceAll('{id}', hotelId);
  }
  
  static String getHotelAvailability(String hotelId) {
    return hotelAvailability.replaceAll('{id}', hotelId);
  }
  
  static String getAddToFavorites(String hotelId) {
    return addToFavorites.replaceAll('{id}', hotelId);
  }
  
  static String getBookingDetails(String bookingId) {
    return bookingDetails.replaceAll('{id}', bookingId);
  }
  
  static String getCancelBooking(String bookingId) {
    return cancelBooking.replaceAll('{id}', bookingId);
  }
  
  static String getProductDetails(String productId) {
    return productDetails.replaceAll('{id}', productId);
  }
  
  static String getPaymentStatus(String paymentId) {
    return paymentStatus.replaceAll('{id}', paymentId);
  }
  
  // Full URL Methods
  static String getFullUrl(String endpoint) {
    return baseUrl + endpoint;
  }
  
  static String getFullHotelDetailsUrl(String hotelId) {
    return baseUrl + getHotelDetails(hotelId);
  }
  
  static String getFullHotelRoomsUrl(String hotelId) {
    return baseUrl + getHotelRooms(hotelId);
  }
  
  static String getFullHotelAvailabilityUrl(String hotelId) {
    return baseUrl + getHotelAvailability(hotelId);
  }
  
  static String getFullBookingDetailsUrl(String bookingId) {
    return baseUrl + getBookingDetails(bookingId);
  }
  
  static String getFullProductDetailsUrl(String productId) {
    return baseUrl + getProductDetails(productId);
  }
}
