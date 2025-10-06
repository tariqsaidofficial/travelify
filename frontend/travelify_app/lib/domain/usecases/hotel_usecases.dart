import '../entities/hotel_entity.dart';
import '../repositories/hotel_repository_interface.dart';

class GetHotelsUseCase {
  final HotelRepositoryInterface repository;

  GetHotelsUseCase(this.repository);

  Future<List<HotelEntity>> call({
    int page = 1,
    int limit = 20,
    String? location,
    DateTime? checkIn,
    DateTime? checkOut,
    int? guests,
    double? minPrice,
    double? maxPrice,
    List<String>? amenities,
  }) async {
    return await repository.getHotels(
      page: page,
      limit: limit,
      location: location,
      checkIn: checkIn,
      checkOut: checkOut,
      guests: guests,
      minPrice: minPrice,
      maxPrice: maxPrice,
      amenities: amenities,
    );
  }
}

class SearchHotelsUseCase {
  final HotelRepositoryInterface repository;

  SearchHotelsUseCase(this.repository);

  Future<List<HotelEntity>> call(
    String query, {
    int page = 1,
    int limit = 20,
  }) async {
    if (query.trim().isEmpty) {
      throw ArgumentError('Search query cannot be empty');
    }
    return await repository.searchHotels(query, page: page, limit: limit);
  }
}

class GetHotelByIdUseCase {
  final HotelRepositoryInterface repository;

  GetHotelByIdUseCase(this.repository);

  Future<HotelEntity> call(String hotelId) async {
    if (hotelId.trim().isEmpty) {
      throw ArgumentError('Hotel ID cannot be empty');
    }
    return await repository.getHotelById(hotelId);
  }
}

class GetFeaturedHotelsUseCase {
  final HotelRepositoryInterface repository;

  GetFeaturedHotelsUseCase(this.repository);

  Future<List<HotelEntity>> call() async {
    return await repository.getFeaturedHotels();
  }
}

class GetNearbyHotelsUseCase {
  final HotelRepositoryInterface repository;

  GetNearbyHotelsUseCase(this.repository);

  Future<List<HotelEntity>> call(
    double latitude,
    double longitude, {
    double radius = 10.0,
  }) async {
    if (latitude < -90 || latitude > 90) {
      throw ArgumentError('Invalid latitude');
    }
    if (longitude < -180 || longitude > 180) {
      throw ArgumentError('Invalid longitude');
    }
    if (radius <= 0) {
      throw ArgumentError('Radius must be positive');
    }

    return await repository.getNearbyHotels(
      latitude,
      longitude,
      radius: radius,
    );
  }
}

class GetHotelRoomTypesUseCase {
  final HotelRepositoryInterface repository;

  GetHotelRoomTypesUseCase(this.repository);

  Future<List<RoomTypeEntity>> call(String hotelId) async {
    if (hotelId.trim().isEmpty) {
      throw ArgumentError('Hotel ID cannot be empty');
    }
    return await repository.getHotelRoomTypes(hotelId);
  }
}

class CheckRoomAvailabilityUseCase {
  final HotelRepositoryInterface repository;

  CheckRoomAvailabilityUseCase(this.repository);

  Future<bool> call(
    String roomTypeId,
    DateTime checkIn,
    DateTime checkOut,
    int rooms,
  ) async {
    if (roomTypeId.trim().isEmpty) {
      throw ArgumentError('Room type ID cannot be empty');
    }
    if (checkOut.isBefore(checkIn) || checkOut.isAtSameMomentAs(checkIn)) {
      throw ArgumentError('Check-out date must be after check-in date');
    }
    if (rooms <= 0) {
      throw ArgumentError('Number of rooms must be positive');
    }

    return await repository.checkRoomAvailability(
      roomTypeId,
      checkIn,
      checkOut,
      rooms,
    );
  }
}

class GetHotelReviewsUseCase {
  final HotelRepositoryInterface repository;

  GetHotelReviewsUseCase(this.repository);

  Future<List<ReviewEntity>> call(
    String hotelId, {
    int page = 1,
    int limit = 10,
  }) async {
    if (hotelId.trim().isEmpty) {
      throw ArgumentError('Hotel ID cannot be empty');
    }
    return await repository.getHotelReviews(
      hotelId,
      page: page,
      limit: limit,
    );
  }
}
