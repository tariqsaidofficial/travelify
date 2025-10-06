import 'package:dartz/dartz.dart';
import '../../../core/errors/failures.dart';
import '../../entities/hotel_entity.dart';
import '../../repositories/hotel_repository.dart';

class GetHotelsUseCase {
  final HotelRepository repository;

  GetHotelsUseCase(this.repository);

  Future<Either<Failure, List<HotelEntity>>> call(GetHotelsParams params) async {
    return await repository.getHotels(
      page: params.page,
      limit: params.limit,
      search: params.search,
      city: params.city,
      country: params.country,
      minPrice: params.minPrice,
      maxPrice: params.maxPrice,
      minRating: params.minRating,
      amenities: params.amenities,
    );
  }
}

class GetHotelsParams {
  final int page;
  final int limit;
  final String? search;
  final String? city;
  final String? country;
  final double? minPrice;
  final double? maxPrice;
  final double? minRating;
  final List<String>? amenities;

  GetHotelsParams({
    this.page = 1,
    this.limit = 20,
    this.search,
    this.city,
    this.country,
    this.minPrice,
    this.maxPrice,
    this.minRating,
    this.amenities,
  });
}
