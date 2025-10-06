class RouteNames {
  // Root
  static const String root = '/';
  
  // Onboarding
  static const String onboarding = '/onboarding';
  
  // Authentication
  static const String login = '/login';
  static const String register = '/register';
  static const String forgotPassword = '/forgot-password';
  static const String resetPassword = '/reset-password';
  
  // Main Navigation
  static const String home = '/home';
  static const String hotels = '/hotels';
  static const String commerce = '/commerce';
  static const String bookings = '/bookings';
  static const String profile = '/profile';
  
  // Hotels
  static const String hotelDetails = '/hotels/:hotelId';
  static const String hotelSearch = '/hotels/search';
  static const String roomSelection = '/hotels/:hotelId/rooms';
  static const String hotelBooking = '/hotels/:hotelId/booking';
  static const String hotelReviews = '/hotels/:hotelId/reviews';
  static const String hotelPhotos = '/hotels/:hotelId/photos';
  static const String favorites = '/favorites';
  static const String comparison = '/comparison';
  
  // Booking
  static const String bookingDetails = '/bookings/:bookingId';
  static const String bookingConfirmation = '/booking-confirmation';
  static const String bookingHistory = '/booking-history';
  static const String cancelBooking = '/bookings/:bookingId/cancel';
  static const String modifyBooking = '/bookings/:bookingId/modify';
  
  // Commerce
  static const String products = '/products';
  static const String productDetails = '/products/:productId';
  static const String categories = '/categories';
  static const String cart = '/cart';
  static const String checkout = '/checkout';
  static const String orders = '/orders';
  static const String orderDetails = '/orders/:orderId';
  static const String orderHistory = '/order-history';
  
  // Payment
  static const String payment = '/payment';
  static const String paymentMethods = '/payment-methods';
  static const String addPaymentMethod = '/payment-methods/add';
  static const String paymentSuccess = '/payment-success';
  static const String paymentFailed = '/payment-failed';
  
  // Profile
  static const String editProfile = '/profile/edit';
  static const String settings = '/settings';
  static const String notifications = '/notifications';
  static const String notificationSettings = '/settings/notifications';
  static const String languageSettings = '/settings/language';
  static const String themeSettings = '/settings/theme';
  static const String currencySettings = '/settings/currency';
  static const String changePassword = '/profile/change-password';
  static const String deleteAccount = '/profile/delete-account';
  
  // Loyalty
  static const String loyaltyPoints = '/loyalty';
  static const String pointsHistory = '/loyalty/history';
  static const String redeemPoints = '/loyalty/redeem';
  static const String rewards = '/rewards';
  
  // Support
  static const String helpCenter = '/help';
  static const String faq = '/faq';
  static const String contactUs = '/contact';
  static const String aboutUs = '/about';
  static const String termsOfService = '/terms';
  static const String privacyPolicy = '/privacy';
  
  // Error
  static const String notFound = '/404';
  static const String error = '/error';
  
  // Utility methods
  static String getHotelDetails(String hotelId) {
    return hotelDetails.replaceAll(':hotelId', hotelId);
  }
  
  static String getRoomSelection(String hotelId) {
    return roomSelection.replaceAll(':hotelId', hotelId);
  }
  
  static String getHotelBooking(String hotelId) {
    return hotelBooking.replaceAll(':hotelId', hotelId);
  }
  
  static String getHotelReviews(String hotelId) {
    return hotelReviews.replaceAll(':hotelId', hotelId);
  }
  
  static String getHotelPhotos(String hotelId) {
    return hotelPhotos.replaceAll(':hotelId', hotelId);
  }
  
  static String getBookingDetails(String bookingId) {
    return bookingDetails.replaceAll(':bookingId', bookingId);
  }
  
  static String getCancelBooking(String bookingId) {
    return cancelBooking.replaceAll(':bookingId', bookingId);
  }
  
  static String getModifyBooking(String bookingId) {
    return modifyBooking.replaceAll(':bookingId', bookingId);
  }
  
  static String getProductDetails(String productId) {
    return productDetails.replaceAll(':productId', productId);
  }
  
  static String getOrderDetails(String orderId) {
    return orderDetails.replaceAll(':orderId', orderId);
  }
}
