import 'package:dartz/dartz.dart';

import '../../core/constants/api_endpoints.dart';
import '../../core/errors/exceptions.dart';
import '../../core/errors/failures.dart';
import '../../core/network/api_client.dart';
import '../../core/network/network_info.dart';
import '../../domain/entities/hotel_entity.dart';
import '../../domain/repositories/hotel_repository.dart';
import '../models/hotel_model.dart';

class HotelRepositoryImpl implements HotelRepository {
  final ApiClient _apiClient;
  final NetworkInfo _networkInfo;

  HotelRepositoryImpl({
    required ApiClient apiClient,
    required NetworkInfo networkInfo,
  })  : _apiClient = apiClient,
        _networkInfo = networkInfo;

  @override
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
  }) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final queryParams = <String, dynamic>{
        'page': page,
        'limit': limit,
        if (search != null) 'search': search,
        if (city != null) 'city': city,
        if (country != null) 'country': country,
        if (minPrice != null) 'min_price': minPrice,
        if (maxPrice != null) 'max_price': maxPrice,
        if (minRating != null) 'min_rating': minRating,
        if (amenities != null) 'amenities': amenities.join(','),
      };

      final response = await _apiClient.get(
        ApiEndpoints.hotels,
        queryParameters: queryParams,
      );

      if (response.statusCode == 200) {
        final List<dynamic> hotelsJson = response.data['results'] ?? [];
        final hotels = hotelsJson
            .map((json) => HotelModel.fromJson(json))
            .toList();
        return Right(hotels);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to get hotels'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, HotelEntity>> getHotelById(String hotelId) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.get(
        ApiEndpoints.getHotelDetails(hotelId),
      );

      if (response.statusCode == 200) {
        final hotel = HotelModel.fromJson(response.data);
        return Right(hotel);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to get hotel'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, List<RoomTypeEntity>>> getHotelRooms(String hotelId) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.get(
        ApiEndpoints.getHotelRooms(hotelId),
      );

      if (response.statusCode == 200) {
        final List<dynamic> roomsJson = response.data['results'] ?? [];
        final rooms = roomsJson
            .map((json) => RoomTypeModel.fromJson(json))
            .toList();
        return Right(rooms);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to get rooms'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, Map<String, dynamic>>> getHotelAvailability(
    String hotelId,
    DateTime checkIn,
    DateTime checkOut,
    int guests,
  ) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.get(
        ApiEndpoints.getHotelAvailability(hotelId),
        queryParameters: {
          'check_in': checkIn.toIso8601String().split('T')[0],
          'check_out': checkOut.toIso8601String().split('T')[0],
          'guests': guests,
        },
      );

      if (response.statusCode == 200) {
        return Right(response.data);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to get availability'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, List<HotelEntity>>> searchHotels({
    required String query,
    String? city,
    DateTime? checkIn,
    DateTime? checkOut,
    int? guests,
  }) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final queryParams = <String, dynamic>{
        'q': query,
        if (city != null) 'city': city,
        if (checkIn != null) 'check_in': checkIn.toIso8601String().split('T')[0],
        if (checkOut != null) 'check_out': checkOut.toIso8601String().split('T')[0],
        if (guests != null) 'guests': guests,
      };

      final response = await _apiClient.get(
        ApiEndpoints.searchHotels,
        queryParameters: queryParams,
      );

      if (response.statusCode == 200) {
        final List<dynamic> hotelsJson = response.data['results'] ?? [];
        final hotels = hotelsJson
            .map((json) => HotelModel.fromJson(json))
            .toList();
        return Right(hotels);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Search failed'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, void>> addToFavorites(String hotelId) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.post(
        ApiEndpoints.getAddToFavorites(hotelId),
      );

      if (response.statusCode == 200 || response.statusCode == 201) {
        return const Right(null);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to add to favorites'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, void>> removeFromFavorites(String hotelId) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.delete(
        ApiEndpoints.getAddToFavorites(hotelId),
      );

      if (response.statusCode == 200 || response.statusCode == 204) {
        return const Right(null);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to remove from favorites'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, List<HotelEntity>>> getFavoriteHotels() async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.get(ApiEndpoints.favorites);

      if (response.statusCode == 200) {
        final List<dynamic> hotelsJson = response.data['results'] ?? [];
        final hotels = hotelsJson
            .map((json) => HotelModel.fromJson(json))
            .toList();
        return Right(hotels);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to get favorites'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, List<HotelEntity>>> getFeaturedHotels() async {
    return getHotels(limit: 10); // Get top 10 hotels as featured
  }

  @override
  Future<Either<Failure, List<HotelEntity>>> getNearbyHotels(double lat, double lng) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.get(
        ApiEndpoints.hotels,
        queryParameters: {
          'lat': lat,
          'lng': lng,
          'radius': 50, // 50km radius
          'limit': 20,
        },
      );

      if (response.statusCode == 200) {
        final List<dynamic> hotelsJson = response.data['results'] ?? [];
        final hotels = hotelsJson
            .map((json) => HotelModel.fromJson(json))
            .toList();
        return Right(hotels);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to get nearby hotels'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  Failure _mapExceptionToFailure(AppException exception) {
    if (exception is NetworkException) {
      return NetworkFailure(exception.message);
    } else if (exception is ServerException) {
      return ServerFailure(exception.message);
    } else if (exception is AuthenticationException) {
      return AuthenticationFailure(exception.message);
    } else if (exception is ValidationException) {
      return ValidationFailure(exception.message, fieldErrors: exception.fieldErrors);
    } else if (exception is TimeoutException) {
      return TimeoutFailure(exception.message);
    } else {
      return UnknownFailure(exception.message);
    }
  }
}
