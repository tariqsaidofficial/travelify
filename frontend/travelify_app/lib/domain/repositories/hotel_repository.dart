import 'package:dartz/dartz.dart';
import '../../core/errors/failures.dart';
import '../entities/hotel_entity.dart';

abstract class HotelRepository {
  Future<Either<Failure, List<HotelEntity>>> getHotels({
    int page = 1,
    int limit = 20,
    String? search,
    String? city,
    String? country,
    double? minPrice,
    double? maxPrice,
    double? minRating,
    List<String>? amenities,
  });
  
  Future<Either<Failure, HotelEntity>> getHotelById(String hotelId);
  
  Future<Either<Failure, List<RoomTypeEntity>>> getHotelRooms(String hotelId);
  
  Future<Either<Failure, Map<String, dynamic>>> getHotelAvailability(
    String hotelId,
    DateTime checkIn,
    DateTime checkOut,
    int guests,
  );
  
  Future<Either<Failure, List<HotelEntity>>> searchHotels({
    required String query,
    String? city,
    DateTime? checkIn,
    DateTime? checkOut,
    int? guests,
  });
  
  Future<Either<Failure, void>> addToFavorites(String hotelId);
  Future<Either<Failure, void>> removeFromFavorites(String hotelId);
  Future<Either<Failure, List<HotelEntity>>> getFavoriteHotels();
  
  Future<Either<Failure, List<HotelEntity>>> getFeaturedHotels();
  Future<Either<Failure, List<HotelEntity>>> getNearbyHotels(double lat, double lng);
}
