import '../entities/hotel_entity.dart';

abstract class HotelRepositoryInterface {
  Future<List<HotelEntity>> getHotels({
    int page = 1,
    int limit = 20,
    String? location,
    DateTime? checkIn,
    DateTime? checkOut,
    int? guests,
    double? minPrice,
    double? maxPrice,
    List<String>? amenities,
  });

  Future<List<HotelEntity>> searchHotels(
    String query, {
    int page = 1,
    int limit = 20,
  });

  Future<HotelEntity> getHotelById(String hotelId);

  Future<List<HotelEntity>> getFeaturedHotels();

  Future<List<HotelEntity>> getNearbyHotels(
    double latitude,
    double longitude, {
    double radius = 10.0,
  });

  Future<List<RoomTypeEntity>> getHotelRoomTypes(String hotelId);

  Future<RoomTypeEntity> getRoomTypeById(String roomTypeId);

  Future<List<ReviewEntity>> getHotelReviews(
    String hotelId, {
    int page = 1,
    int limit = 10,
  });

  Future<bool> checkRoomAvailability(
    String roomTypeId,
    DateTime checkIn,
    DateTime checkOut,
    int rooms,
  );
}
