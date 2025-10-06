import 'package:equatable/equatable.dart';
import 'hotel_model.dart';
import 'user_model.dart';

class BookingModel extends Equatable {
  final String id;
  final String userId;
  final String hotelId;
  final String roomTypeId;
  final String bookingNumber;
  final DateTime checkInDate;
  final DateTime checkOutDate;
  final int numGuests;
  final int numRooms;
  final double totalAmount;
  final double commissionAmount;
  final BookingStatus status;
  final PaymentStatus paymentStatus;
  final String? specialRequests;
  final DateTime createdAt;
  final DateTime updatedAt;
  final HotelModel? hotel;
  final RoomTypeModel? roomType;
  final UserModel? user;

  const BookingModel({
    required this.id,
    required this.userId,
    required this.hotelId,
    required this.roomTypeId,
    required this.bookingNumber,
    required this.checkInDate,
    required this.checkOutDate,
    required this.numGuests,
    required this.numRooms,
    required this.totalAmount,
    required this.commissionAmount,
    required this.status,
    required this.paymentStatus,
    this.specialRequests,
    required this.createdAt,
    required this.updatedAt,
    this.hotel,
    this.roomType,
    this.user,
  });

  int get numberOfNights {
    return checkOutDate.difference(checkInDate).inDays;
  }

  double get pricePerNight {
    return numberOfNights > 0 ? totalAmount / numberOfNights : totalAmount;
  }

  String get statusText {
    switch (status) {
      case BookingStatus.pending:
        return 'Pending';
      case BookingStatus.confirmed:
        return 'Confirmed';
      case BookingStatus.cancelled:
        return 'Cancelled';
      case BookingStatus.completed:
        return 'Completed';
    }
  }

  String get paymentStatusText {
    switch (paymentStatus) {
      case PaymentStatus.pending:
        return 'Pending';
      case PaymentStatus.paid:
        return 'Paid';
      case PaymentStatus.refunded:
        return 'Refunded';
    }
  }

  bool get canCancel {
    return status == BookingStatus.pending || status == BookingStatus.confirmed;
  }

  bool get canModify {
    return status == BookingStatus.pending || status == BookingStatus.confirmed;
  }

  factory BookingModel.fromJson(Map<String, dynamic> json) {
    return BookingModel(
      id: json['booking_id'] ?? json['id'] ?? '',
      userId: json['user_id'] ?? '',
      hotelId: json['hotel_id'] ?? '',
      roomTypeId: json['room_type_id'] ?? '',
      bookingNumber: json['booking_number'] ?? '',
      checkInDate: DateTime.parse(json['check_in_date']),
      checkOutDate: DateTime.parse(json['check_out_date']),
      numGuests: json['num_guests'] ?? 1,
      numRooms: json['num_rooms'] ?? 1,
      totalAmount: (json['total_amount'] ?? 0.0).toDouble(),
      commissionAmount: (json['commission_amount'] ?? 0.0).toDouble(),
      status: BookingStatus.fromString(json['status'] ?? 'PENDING'),
      paymentStatus: PaymentStatus.fromString(json['payment_status'] ?? 'PENDING'),
      specialRequests: json['special_requests'],
      createdAt: DateTime.parse(json['created_at'] ?? DateTime.now().toIso8601String()),
      updatedAt: DateTime.parse(json['updated_at'] ?? DateTime.now().toIso8601String()),
      hotel: json['hotel'] != null ? HotelModel.fromJson(json['hotel']) : null,
      roomType: json['room_type'] != null ? RoomTypeModel.fromJson(json['room_type']) : null,
      user: json['user'] != null ? UserModel.fromJson(json['user']) : null,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'booking_id': id,
      'user_id': userId,
      'hotel_id': hotelId,
      'room_type_id': roomTypeId,
      'booking_number': bookingNumber,
      'check_in_date': checkInDate.toIso8601String().split('T')[0],
      'check_out_date': checkOutDate.toIso8601String().split('T')[0],
      'num_guests': numGuests,
      'num_rooms': numRooms,
      'total_amount': totalAmount,
      'commission_amount': commissionAmount,
      'status': status.value,
      'payment_status': paymentStatus.value,
      'special_requests': specialRequests,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
      'hotel': hotel?.toJson(),
      'room_type': roomType?.toJson(),
      'user': user?.toJson(),
    };
  }

  BookingModel copyWith({
    String? id,
    String? userId,
    String? hotelId,
    String? roomTypeId,
    String? bookingNumber,
    DateTime? checkInDate,
    DateTime? checkOutDate,
    int? numGuests,
    int? numRooms,
    double? totalAmount,
    double? commissionAmount,
    BookingStatus? status,
    PaymentStatus? paymentStatus,
    String? specialRequests,
    DateTime? createdAt,
    DateTime? updatedAt,
    HotelModel? hotel,
    RoomTypeModel? roomType,
    UserModel? user,
  }) {
    return BookingModel(
      id: id ?? this.id,
      userId: userId ?? this.userId,
      hotelId: hotelId ?? this.hotelId,
      roomTypeId: roomTypeId ?? this.roomTypeId,
      bookingNumber: bookingNumber ?? this.bookingNumber,
      checkInDate: checkInDate ?? this.checkInDate,
      checkOutDate: checkOutDate ?? this.checkOutDate,
      numGuests: numGuests ?? this.numGuests,
      numRooms: numRooms ?? this.numRooms,
      totalAmount: totalAmount ?? this.totalAmount,
      commissionAmount: commissionAmount ?? this.commissionAmount,
      status: status ?? this.status,
      paymentStatus: paymentStatus ?? this.paymentStatus,
      specialRequests: specialRequests ?? this.specialRequests,
      createdAt: createdAt ?? this.createdAt,
      updatedAt: updatedAt ?? this.updatedAt,
      hotel: hotel ?? this.hotel,
      roomType: roomType ?? this.roomType,
      user: user ?? this.user,
    );
  }

  @override
  List<Object?> get props => [
        id,
        userId,
        hotelId,
        roomTypeId,
        bookingNumber,
        checkInDate,
        checkOutDate,
        numGuests,
        numRooms,
        totalAmount,
        commissionAmount,
        status,
        paymentStatus,
        specialRequests,
        createdAt,
        updatedAt,
        hotel,
        roomType,
        user,
      ];
}

enum BookingStatus {
  pending('PENDING'),
  confirmed('CONFIRMED'),
  cancelled('CANCELLED'),
  completed('COMPLETED');

  const BookingStatus(this.value);
  final String value;

  static BookingStatus fromString(String value) {
    return BookingStatus.values.firstWhere(
      (status) => status.value == value,
      orElse: () => BookingStatus.pending,
    );
  }
}

enum PaymentStatus {
  pending('PENDING'),
  paid('PAID'),
  refunded('REFUNDED');

  const PaymentStatus(this.value);
  final String value;

  static PaymentStatus fromString(String value) {
    return PaymentStatus.values.firstWhere(
      (status) => status.value == value,
      orElse: () => PaymentStatus.pending,
    );
  }
}
