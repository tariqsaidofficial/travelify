import 'package:equatable/equatable.dart';

class HotelModel extends Equatable {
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
  final List<RoomTypeModel>? roomTypes;
  final double? minPrice;
  final double? maxPrice;

  const HotelModel({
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

  String get fullAddress => '$address, $city, $country';
  
  String get mainImage => images.isNotEmpty ? images.first : '';
  
  String get ratingText => ratingAvg.toStringAsFixed(1);
  
  bool get hasWifi => amenities['wifi'] == true;
  bool get hasParking => amenities['parking'] == true;
  bool get hasPool => amenities['pool'] == true;
  bool get hasGym => amenities['gym'] == true;
  bool get hasRestaurant => amenities['restaurant'] == true;

  factory HotelModel.fromJson(Map<String, dynamic> json) {
    return HotelModel(
      id: json['hotel_id'] ?? json['id'] ?? '',
      ownerId: json['owner_id'] ?? '',
      name: json['name'] ?? '',
      description: json['description'] ?? '',
      address: json['address'] ?? '',
      city: json['city'] ?? '',
      country: json['country'] ?? '',
      locationLat: (json['location_lat'] ?? 0.0).toDouble(),
      locationLng: (json['location_lng'] ?? 0.0).toDouble(),
      ratingAvg: (json['rating_avg'] ?? 0.0).toDouble(),
      totalReviews: json['total_reviews'] ?? 0,
      isActive: json['is_active'] ?? true,
      checkInTime: json['check_in_time'] ?? '14:00',
      checkOutTime: json['check_out_time'] ?? '11:00',
      amenities: Map<String, dynamic>.from(json['amenities'] ?? {}),
      images: List<String>.from(json['images'] ?? []),
      policies: Map<String, dynamic>.from(json['policies'] ?? {}),
      createdAt: DateTime.parse(json['created_at'] ?? DateTime.now().toIso8601String()),
      updatedAt: DateTime.parse(json['updated_at'] ?? DateTime.now().toIso8601String()),
      roomTypes: json['room_types'] != null
          ? (json['room_types'] as List)
              .map((room) => RoomTypeModel.fromJson(room))
              .toList()
          : null,
      minPrice: json['min_price']?.toDouble(),
      maxPrice: json['max_price']?.toDouble(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'hotel_id': id,
      'owner_id': ownerId,
      'name': name,
      'description': description,
      'address': address,
      'city': city,
      'country': country,
      'location_lat': locationLat,
      'location_lng': locationLng,
      'rating_avg': ratingAvg,
      'total_reviews': totalReviews,
      'is_active': isActive,
      'check_in_time': checkInTime,
      'check_out_time': checkOutTime,
      'amenities': amenities,
      'images': images,
      'policies': policies,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
      'room_types': roomTypes?.map((room) => room.toJson()).toList(),
      'min_price': minPrice,
      'max_price': maxPrice,
    };
  }

  HotelModel copyWith({
    String? id,
    String? ownerId,
    String? name,
    String? description,
    String? address,
    String? city,
    String? country,
    double? locationLat,
    double? locationLng,
    double? ratingAvg,
    int? totalReviews,
    bool? isActive,
    String? checkInTime,
    String? checkOutTime,
    Map<String, dynamic>? amenities,
    List<String>? images,
    Map<String, dynamic>? policies,
    DateTime? createdAt,
    DateTime? updatedAt,
    List<RoomTypeModel>? roomTypes,
    double? minPrice,
    double? maxPrice,
  }) {
    return HotelModel(
      id: id ?? this.id,
      ownerId: ownerId ?? this.ownerId,
      name: name ?? this.name,
      description: description ?? this.description,
      address: address ?? this.address,
      city: city ?? this.city,
      country: country ?? this.country,
      locationLat: locationLat ?? this.locationLat,
      locationLng: locationLng ?? this.locationLng,
      ratingAvg: ratingAvg ?? this.ratingAvg,
      totalReviews: totalReviews ?? this.totalReviews,
      isActive: isActive ?? this.isActive,
      checkInTime: checkInTime ?? this.checkInTime,
      checkOutTime: checkOutTime ?? this.checkOutTime,
      amenities: amenities ?? this.amenities,
      images: images ?? this.images,
      policies: policies ?? this.policies,
      createdAt: createdAt ?? this.createdAt,
      updatedAt: updatedAt ?? this.updatedAt,
      roomTypes: roomTypes ?? this.roomTypes,
      minPrice: minPrice ?? this.minPrice,
      maxPrice: maxPrice ?? this.maxPrice,
    );
  }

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

class RoomTypeModel extends Equatable {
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

  const RoomTypeModel({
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

  String get mainImage => images.isNotEmpty ? images.first : '';
  String get priceText => '\$${basePrice.toStringAsFixed(0)}';
  String get capacityText => '$capacity guest${capacity > 1 ? 's' : ''}';

  factory RoomTypeModel.fromJson(Map<String, dynamic> json) {
    return RoomTypeModel(
      id: json['room_type_id'] ?? json['id'] ?? '',
      hotelId: json['hotel_id'] ?? '',
      name: json['name'] ?? '',
      description: json['description'] ?? '',
      capacity: json['capacity'] ?? 1,
      basePrice: (json['base_price'] ?? 0.0).toDouble(),
      images: List<String>.from(json['images'] ?? []),
      amenities: Map<String, dynamic>.from(json['amenities'] ?? {}),
      isAvailable: json['is_available'] ?? true,
      quantity: json['quantity'] ?? 0,
      createdAt: DateTime.parse(json['created_at'] ?? DateTime.now().toIso8601String()),
      updatedAt: DateTime.parse(json['updated_at'] ?? DateTime.now().toIso8601String()),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'room_type_id': id,
      'hotel_id': hotelId,
      'name': name,
      'description': description,
      'capacity': capacity,
      'base_price': basePrice,
      'images': images,
      'amenities': amenities,
      'is_available': isAvailable,
      'quantity': quantity,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
    };
  }

  RoomTypeModel copyWith({
    String? id,
    String? hotelId,
    String? name,
    String? description,
    int? capacity,
    double? basePrice,
    List<String>? images,
    Map<String, dynamic>? amenities,
    bool? isAvailable,
    int? quantity,
    DateTime? createdAt,
    DateTime? updatedAt,
  }) {
    return RoomTypeModel(
      id: id ?? this.id,
      hotelId: hotelId ?? this.hotelId,
      name: name ?? this.name,
      description: description ?? this.description,
      capacity: capacity ?? this.capacity,
      basePrice: basePrice ?? this.basePrice,
      images: images ?? this.images,
      amenities: amenities ?? this.amenities,
      isAvailable: isAvailable ?? this.isAvailable,
      quantity: quantity ?? this.quantity,
      createdAt: createdAt ?? this.createdAt,
      updatedAt: updatedAt ?? this.updatedAt,
    );
  }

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
