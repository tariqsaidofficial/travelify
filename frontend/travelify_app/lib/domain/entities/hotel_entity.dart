import 'package:equatable/equatable.dart';

class HotelEntity extends Equatable {

  const HotelEntity({
    required this.id,
    required this.ownerId,
    required this.name,
    required this.description,
    required this.address,
    required this.city,
    required this.country,
    required this.locationLat,
    required this.locationLng,
    required this.ratingAvg,
    required this.totalReviews,
    required this.isActive,
    required this.checkInTime,
    required this.checkOutTime,
    required this.amenities,
    required this.images,
    required this.policies,
    required this.createdAt,
    required this.updatedAt,
    this.roomTypes,
    this.minPrice,
    this.maxPrice,
  });
  final String id;
  final String ownerId;
  final String name;
  final String description;
  final String address;
  final String city;
  final String country;
  final double locationLat;
  final double locationLng;
  final double ratingAvg;
  final int totalReviews;
  final bool isActive;
  final String checkInTime;
  final String checkOutTime;
  final Map<String, dynamic> amenities;
  final List<String> images;
  final Map<String, dynamic> policies;
  final DateTime createdAt;
  final DateTime updatedAt;
  final List<RoomTypeEntity>? roomTypes;
  final double? minPrice;
  final double? maxPrice;

  String get fullAddress => '$address, $city, $country';
  String get mainImage => images.isNotEmpty ? images.first : '';
  String get ratingText => ratingAvg.toStringAsFixed(1);
  
  bool get hasWifi => amenities['wifi'] == true;
  bool get hasParking => amenities['parking'] == true;
  bool get hasPool => amenities['pool'] == true;
  bool get hasGym => amenities['gym'] == true;
  bool get hasRestaurant => amenities['restaurant'] == true;

  @override
  List<Object?> get props => [
        id,
        ownerId,
        name,
        description,
        address,
        city,
        country,
        locationLat,
        locationLng,
        ratingAvg,
        totalReviews,
        isActive,
        checkInTime,
        checkOutTime,
        amenities,
        images,
        policies,
        createdAt,
        updatedAt,
        roomTypes,
        minPrice,
        maxPrice,
      ];
}

class RoomTypeEntity extends Equatable {

  const RoomTypeEntity({
    required this.id,
    required this.hotelId,
    required this.name,
    required this.description,
    required this.capacity,
    required this.basePrice,
    required this.images,
    required this.amenities,
    required this.isAvailable,
    required this.quantity,
    required this.createdAt,
    required this.updatedAt,
  });
  final String id;
  final String hotelId;
  final String name;
  final String description;
  final int capacity;
  final double basePrice;
  final List<String> images;
  final Map<String, dynamic> amenities;
  final bool isAvailable;
  final int quantity;
  final DateTime createdAt;
  final DateTime updatedAt;

  String get mainImage => images.isNotEmpty ? images.first : '';
  String get priceText => '\$${basePrice.toStringAsFixed(0)}';
  String get capacityText => '$capacity guest${capacity > 1 ? 's' : ''}';

  @override
  List<Object?> get props => [
        id,
        hotelId,
        name,
        description,
        capacity,
        basePrice,
        images,
        amenities,
        isAvailable,
        quantity,
        createdAt,
        updatedAt,
      ];
}
