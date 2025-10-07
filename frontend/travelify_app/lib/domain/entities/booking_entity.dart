import 'package:equatable/equatable.dart';

class BookingEntity extends Equatable {

  const BookingEntity({
    required this.id,
    required this.userId,
    required this.hotelId,
    required this.roomTypeId,
    required this.checkInDate,
    required this.checkOutDate,
    required this.adults,
    required this.children,
    required this.rooms,
    required this.totalAmount,
    required this.status,
    required this.paymentStatus,
    required this.createdAt,
    this.updatedAt,
    this.specialRequests,
    this.guestDetails,
  });
  final String id;
  final String userId;
  final String hotelId;
  final String roomTypeId;
  final DateTime checkInDate;
  final DateTime checkOutDate;
  final int adults;
  final int children;
  final int rooms;
  final double totalAmount;
  final String status;
  final String paymentStatus;
  final DateTime createdAt;
  final DateTime? updatedAt;
  final String? specialRequests;
  final Map<String, dynamic>? guestDetails;

  // Computed properties
  int get totalGuests => adults + children;
  int get totalNights => checkOutDate.difference(checkInDate).inDays;
  double get pricePerNight => totalAmount / totalNights;
  
  bool get isActive => status == 'confirmed' || status == 'checked_in';
  bool get canCancel => status == 'confirmed' && 
                       checkInDate.isAfter(DateTime.now().add(const Duration(hours: 24)));
  bool get canModify => status == 'confirmed' && 
                       checkInDate.isAfter(DateTime.now().add(const Duration(hours: 48)));

  @override
  List<Object?> get props => [
        id,
        userId,
        hotelId,
        roomTypeId,
        checkInDate,
        checkOutDate,
        adults,
        children,
        rooms,
        totalAmount,
        status,
        paymentStatus,
        createdAt,
        updatedAt,
        specialRequests,
        guestDetails,
      ];
}

class GuestDetailsEntity extends Equatable {

  const GuestDetailsEntity({
    required this.firstName,
    required this.lastName,
    required this.email,
    required this.phoneNumber,
    this.nationality,
    this.dateOfBirth,
  });
  final String firstName;
  final String lastName;
  final String email;
  final String phoneNumber;
  final String? nationality;
  final DateTime? dateOfBirth;

  String get fullName => '$firstName $lastName';

  @override
  List<Object?> get props => [
        firstName,
        lastName,
        email,
        phoneNumber,
        nationality,
        dateOfBirth,
      ];
}
