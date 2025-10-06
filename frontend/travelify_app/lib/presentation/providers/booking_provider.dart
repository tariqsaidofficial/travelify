import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/booking_model.dart';
import '../../data/models/hotel_model.dart';

// Booking state class
class BookingState {
  final List<BookingModel> bookings;
  final BookingModel? selectedBooking;
  final BookingModel? currentBooking;
  final bool isLoading;
  final String? error;
  final DateTime? checkInDate;
  final DateTime? checkOutDate;
  final int numGuests;
  final int numRooms;
  final HotelModel? selectedHotel;
  final RoomTypeModel? selectedRoom;
  final double? totalAmount;
  final String? specialRequests;

  const BookingState({
    this.bookings = const [],
    this.selectedBooking,
    this.currentBooking,
    this.isLoading = false,
    this.error,
    this.checkInDate,
    this.checkOutDate,
    this.numGuests = 1,
    this.numRooms = 1,
    this.selectedHotel,
    this.selectedRoom,
    this.totalAmount,
    this.specialRequests,
  });

  BookingState copyWith({
    List<BookingModel>? bookings,
    BookingModel? selectedBooking,
    BookingModel? currentBooking,
    bool? isLoading,
    String? error,
    DateTime? checkInDate,
    DateTime? checkOutDate,
    int? numGuests,
    int? numRooms,
    HotelModel? selectedHotel,
    RoomTypeModel? selectedRoom,
    double? totalAmount,
    String? specialRequests,
  }) {
    return BookingState(
      bookings: bookings ?? this.bookings,
      selectedBooking: selectedBooking ?? this.selectedBooking,
      currentBooking: currentBooking ?? this.currentBooking,
      isLoading: isLoading ?? this.isLoading,
      error: error,
      checkInDate: checkInDate ?? this.checkInDate,
      checkOutDate: checkOutDate ?? this.checkOutDate,
      numGuests: numGuests ?? this.numGuests,
      numRooms: numRooms ?? this.numRooms,
      selectedHotel: selectedHotel ?? this.selectedHotel,
      selectedRoom: selectedRoom ?? this.selectedRoom,
      totalAmount: totalAmount ?? this.totalAmount,
      specialRequests: specialRequests ?? this.specialRequests,
    );
  }

  int get numberOfNights {
    if (checkInDate == null || checkOutDate == null) return 0;
    return checkOutDate!.difference(checkInDate!).inDays;
  }

  bool get canProceedToPayment {
    return selectedHotel != null &&
           selectedRoom != null &&
           checkInDate != null &&
           checkOutDate != null &&
           totalAmount != null &&
           totalAmount! > 0;
  }
}

// Booking notifier
class BookingNotifier extends StateNotifier<BookingState> {
  BookingNotifier() : super(const BookingState());

  // Set booking dates
  void setBookingDates(DateTime checkIn, DateTime checkOut) {
    if (checkOut.isBefore(checkIn) || checkOut.isAtSameMomentAs(checkIn)) {
      state = state.copyWith(error: 'Check-out date must be after check-in date');
      return;
    }

    state = state.copyWith(
      checkInDate: checkIn,
      checkOutDate: checkOut,
      error: null,
    );
    
    _calculateTotalAmount();
  }

  // Set number of guests
  void setNumGuests(int guests) {
    if (guests < 1) return;
    
    state = state.copyWith(
      numGuests: guests,
      error: null,
    );
    
    _calculateTotalAmount();
  }

  // Set number of rooms
  void setNumRooms(int rooms) {
    if (rooms < 1) return;
    
    state = state.copyWith(
      numRooms: rooms,
      error: null,
    );
    
    _calculateTotalAmount();
  }

  // Set selected hotel
  void setSelectedHotel(HotelModel hotel) {
    state = state.copyWith(
      selectedHotel: hotel,
      selectedRoom: null, // Reset room selection
      totalAmount: null,
      error: null,
    );
  }

  // Set selected room
  void setSelectedRoom(RoomTypeModel room) {
    state = state.copyWith(
      selectedRoom: room,
      error: null,
    );
    
    _calculateTotalAmount();
  }

  // Set special requests
  void setSpecialRequests(String requests) {
    state = state.copyWith(
      specialRequests: requests,
      error: null,
    );
  }

  // Calculate total amount
  void _calculateTotalAmount() {
    if (state.selectedRoom == null || 
        state.checkInDate == null || 
        state.checkOutDate == null) {
      return;
    }

    final nights = state.numberOfNights;
    final roomPrice = state.selectedRoom!.basePrice;
    final totalAmount = roomPrice * nights * state.numRooms;

    state = state.copyWith(totalAmount: totalAmount);
  }

  // Create booking
  Future<bool> createBooking() async {
    if (!state.canProceedToPayment) {
      state = state.copyWith(error: 'Please complete all booking details');
      return false;
    }

    state = state.copyWith(isLoading: true, error: null);

    try {
      // Simulate API call
      await Future.delayed(const Duration(seconds: 2));

      final booking = BookingModel(
        id: DateTime.now().millisecondsSinceEpoch.toString(),
        userId: 'current_user_id', // Get from auth provider
        hotelId: state.selectedHotel!.id,
        roomTypeId: state.selectedRoom!.id,
        bookingNumber: 'BK${DateTime.now().millisecondsSinceEpoch}',
        checkInDate: state.checkInDate!,
        checkOutDate: state.checkOutDate!,
        numGuests: state.numGuests,
        numRooms: state.numRooms,
        totalAmount: state.totalAmount!,
        commissionAmount: state.totalAmount! * 0.1, // 10% commission
        status: BookingStatus.pending,
        paymentStatus: PaymentStatus.pending,
        specialRequests: state.specialRequests,
        createdAt: DateTime.now(),
        updatedAt: DateTime.now(),
        hotel: state.selectedHotel,
        roomType: state.selectedRoom,
      );

      state = state.copyWith(
        currentBooking: booking,
        isLoading: false,
        error: null,
      );

      return true;
    } catch (e) {
      state = state.copyWith(
        isLoading: false,
        error: e.toString(),
      );
      return false;
    }
  }

  // Load user bookings
  Future<void> loadBookings() async {
    state = state.copyWith(isLoading: true, error: null);

    try {
      // Simulate API call
      await Future.delayed(const Duration(seconds: 1));

      // Mock bookings data
      final bookings = <BookingModel>[
        // Add mock bookings here
      ];

      state = state.copyWith(
        bookings: bookings,
        isLoading: false,
        error: null,
      );
    } catch (e) {
      state = state.copyWith(
        isLoading: false,
        error: e.toString(),
      );
    }
  }

  // Load booking by ID
  Future<void> loadBookingById(String bookingId) async {
    state = state.copyWith(isLoading: true, error: null);

    try {
      // Simulate API call
      await Future.delayed(const Duration(seconds: 1));

      // Find booking in existing list or fetch from API
      final booking = state.bookings.firstWhere(
        (b) => b.id == bookingId,
        orElse: () => throw Exception('Booking not found'),
      );

      state = state.copyWith(
        selectedBooking: booking,
        isLoading: false,
        error: null,
      );
    } catch (e) {
      state = state.copyWith(
        isLoading: false,
        error: e.toString(),
      );
    }
  }

  // Cancel booking
  Future<bool> cancelBooking(String bookingId) async {
    state = state.copyWith(isLoading: true, error: null);

    try {
      // Simulate API call
      await Future.delayed(const Duration(seconds: 1));

      // Update booking status
      final updatedBookings = state.bookings.map((booking) {
        if (booking.id == bookingId) {
          return booking.copyWith(status: BookingStatus.cancelled);
        }
        return booking;
      }).toList();

      state = state.copyWith(
        bookings: updatedBookings,
        isLoading: false,
        error: null,
      );

      return true;
    } catch (e) {
      state = state.copyWith(
        isLoading: false,
        error: e.toString(),
      );
      return false;
    }
  }

  // Confirm payment
  Future<bool> confirmPayment(String paymentId) async {
    if (state.currentBooking == null) return false;

    state = state.copyWith(isLoading: true, error: null);

    try {
      // Simulate API call
      await Future.delayed(const Duration(seconds: 2));

      final updatedBooking = state.currentBooking!.copyWith(
        status: BookingStatus.confirmed,
        paymentStatus: PaymentStatus.paid,
      );

      // Add to bookings list
      final updatedBookings = [updatedBooking, ...state.bookings];

      state = state.copyWith(
        currentBooking: updatedBooking,
        bookings: updatedBookings,
        isLoading: false,
        error: null,
      );

      return true;
    } catch (e) {
      state = state.copyWith(
        isLoading: false,
        error: e.toString(),
      );
      return false;
    }
  }

  // Clear current booking
  void clearCurrentBooking() {
    state = state.copyWith(
      currentBooking: null,
      selectedHotel: null,
      selectedRoom: null,
      checkInDate: null,
      checkOutDate: null,
      numGuests: 1,
      numRooms: 1,
      totalAmount: null,
      specialRequests: null,
      error: null,
    );
  }

  // Clear error
  void clearError() {
    state = state.copyWith(error: null);
  }

  // Clear selected booking
  void clearSelectedBooking() {
    state = state.copyWith(selectedBooking: null);
  }
}

// Booking provider
final bookingProvider = StateNotifierProvider<BookingNotifier, BookingState>((ref) {
  return BookingNotifier();
});

// Convenience providers
final bookingsListProvider = Provider<List<BookingModel>>((ref) {
  return ref.watch(bookingProvider).bookings;
});

final selectedBookingProvider = Provider<BookingModel?>((ref) {
  return ref.watch(bookingProvider).selectedBooking;
});

final currentBookingProvider = Provider<BookingModel?>((ref) {
  return ref.watch(bookingProvider).currentBooking;
});

final isBookingLoadingProvider = Provider<bool>((ref) {
  return ref.watch(bookingProvider).isLoading;
});

final bookingErrorProvider = Provider<String?>((ref) {
  return ref.watch(bookingProvider).error;
});

final canProceedToPaymentProvider = Provider<bool>((ref) {
  return ref.watch(bookingProvider).canProceedToPayment;
});

final bookingTotalAmountProvider = Provider<double?>((ref) {
  return ref.watch(bookingProvider).totalAmount;
});

final numberOfNightsProvider = Provider<int>((ref) {
  return ref.watch(bookingProvider).numberOfNights;
});
