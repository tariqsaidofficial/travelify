import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/hotel_model.dart';
import '../../data/repositories/hotel_repository.dart';
import '../../core/network/api_client.dart';
import '../../core/network/network_info.dart';

// Repository provider
final hotelRepositoryProvider = Provider<HotelRepositoryImpl>((ref) {
  return HotelRepositoryImpl(
    apiClient: ApiClient.instance,
    networkInfo: NetworkInfoImpl(),
  );
});

// Hotel state class
class HotelState {
  final List<HotelModel> hotels;
  final HotelModel? selectedHotel;
  final List<RoomTypeModel> rooms;
  final List<HotelModel> favoriteHotels;
  final List<HotelModel> featuredHotels;
  final bool isLoading;
  final bool isLoadingMore;
  final String? error;
  final int currentPage;
  final bool hasMoreData;
  final Map<String, dynamic>? filters;

  const HotelState({
    this.hotels = const [],
    this.selectedHotel,
    this.rooms = const [],
    this.favoriteHotels = const [],
    this.featuredHotels = const [],
    this.isLoading = false,
    this.isLoadingMore = false,
    this.error,
    this.currentPage = 1,
    this.hasMoreData = true,
    this.filters,
  });

  HotelState copyWith({
    List<HotelModel>? hotels,
    HotelModel? selectedHotel,
    List<RoomTypeModel>? rooms,
    List<HotelModel>? favoriteHotels,
    List<HotelModel>? featuredHotels,
    bool? isLoading,
    bool? isLoadingMore,
    String? error,
    int? currentPage,
    bool? hasMoreData,
    Map<String, dynamic>? filters,
  }) {
    return HotelState(
      hotels: hotels ?? this.hotels,
      selectedHotel: selectedHotel ?? this.selectedHotel,
      rooms: rooms ?? this.rooms,
      favoriteHotels: favoriteHotels ?? this.favoriteHotels,
      featuredHotels: featuredHotels ?? this.featuredHotels,
      isLoading: isLoading ?? this.isLoading,
      isLoadingMore: isLoadingMore ?? this.isLoadingMore,
      error: error,
      currentPage: currentPage ?? this.currentPage,
      hasMoreData: hasMoreData ?? this.hasMoreData,
      filters: filters ?? this.filters,
    );
  }
}

// Hotel notifier
class HotelNotifier extends StateNotifier<HotelState> {
  final HotelRepositoryImpl _hotelRepository;

  HotelNotifier(this._hotelRepository) : super(const HotelState()) {
    loadFeaturedHotels();
  }

  // Load hotels with pagination
  Future<void> loadHotels({
    bool refresh = false,
    String? search,
    String? city,
    String? country,
    double? minPrice,
    double? maxPrice,
    double? minRating,
    List<String>? amenities,
  }) async {
    if (refresh) {
      state = state.copyWith(
        isLoading: true,
        error: null,
        currentPage: 1,
        hasMoreData: true,
      );
    } else if (state.isLoadingMore || !state.hasMoreData) {
      return;
    } else {
      state = state.copyWith(isLoadingMore: true, error: null);
    }

    final filters = <String, dynamic>{
      if (search != null) 'search': search,
      if (city != null) 'city': city,
      if (country != null) 'country': country,
      if (minPrice != null) 'minPrice': minPrice,
      if (maxPrice != null) 'maxPrice': maxPrice,
      if (minRating != null) 'minRating': minRating,
      if (amenities != null) 'amenities': amenities,
    };

    final result = await _hotelRepository.getHotels(
      page: refresh ? 1 : state.currentPage,
      search: search,
      city: city,
      country: country,
      minPrice: minPrice,
      maxPrice: maxPrice,
      minRating: minRating,
      amenities: amenities,
    );

    result.fold(
      (failure) {
        state = state.copyWith(
          isLoading: false,
          isLoadingMore: false,
          error: failure.message,
        );
      },
      (newHotels) {
        final hotels = refresh 
            ? newHotels.cast<HotelModel>()
            : [...state.hotels, ...newHotels.cast<HotelModel>()];
        
        state = state.copyWith(
          hotels: hotels,
          isLoading: false,
          isLoadingMore: false,
          error: null,
          currentPage: refresh ? 2 : state.currentPage + 1,
          hasMoreData: newHotels.length >= 20,
          filters: filters,
        );
      },
    );
  }

  // Load more hotels (pagination)
  Future<void> loadMoreHotels() async {
    if (state.filters != null) {
      await loadHotels(
        search: state.filters!['search'],
        city: state.filters!['city'],
        country: state.filters!['country'],
        minPrice: state.filters!['minPrice'],
        maxPrice: state.filters!['maxPrice'],
        minRating: state.filters!['minRating'],
        amenities: state.filters!['amenities'],
      );
    } else {
      await loadHotels();
    }
  }

  // Load hotel by ID
  Future<void> loadHotelById(String hotelId) async {
    state = state.copyWith(isLoading: true, error: null);

    final result = await _hotelRepository.getHotelById(hotelId);

    result.fold(
      (failure) {
        state = state.copyWith(
          isLoading: false,
          error: failure.message,
        );
      },
      (hotel) {
        state = state.copyWith(
          selectedHotel: hotel as HotelModel,
          isLoading: false,
          error: null,
        );
      },
    );
  }

  // Load hotel rooms
  Future<void> loadHotelRooms(String hotelId) async {
    state = state.copyWith(isLoading: true, error: null);

    final result = await _hotelRepository.getHotelRooms(hotelId);

    result.fold(
      (failure) {
        state = state.copyWith(
          isLoading: false,
          error: failure.message,
        );
      },
      (rooms) {
        state = state.copyWith(
          rooms: rooms.cast<RoomTypeModel>(),
          isLoading: false,
          error: null,
        );
      },
    );
  }

  // Search hotels
  Future<void> searchHotels({
    required String query,
    String? city,
    DateTime? checkIn,
    DateTime? checkOut,
    int? guests,
  }) async {
    state = state.copyWith(isLoading: true, error: null);

    final result = await _hotelRepository.searchHotels(
      query: query,
      city: city,
      checkIn: checkIn,
      checkOut: checkOut,
      guests: guests,
    );

    result.fold(
      (failure) {
        state = state.copyWith(
          isLoading: false,
          error: failure.message,
        );
      },
      (hotels) {
        state = state.copyWith(
          hotels: hotels.cast<HotelModel>(),
          isLoading: false,
          error: null,
          currentPage: 1,
          hasMoreData: false, // Search results don't support pagination
        );
      },
    );
  }

  // Add to favorites
  Future<bool> addToFavorites(String hotelId) async {
    final result = await _hotelRepository.addToFavorites(hotelId);

    return result.fold(
      (failure) {
        state = state.copyWith(error: failure.message);
        return false;
      },
      (_) {
        // Update hotel in list if it exists
        final updatedHotels = state.hotels.map((hotel) {
          if (hotel.id == hotelId) {
            // Note: This assumes we add an isFavorite field to HotelModel
            return hotel; // For now, just return the same hotel
          }
          return hotel;
        }).toList();

        state = state.copyWith(
          hotels: updatedHotels,
          error: null,
        );
        
        // Reload favorites
        loadFavoriteHotels();
        return true;
      },
    );
  }

  // Remove from favorites
  Future<bool> removeFromFavorites(String hotelId) async {
    final result = await _hotelRepository.removeFromFavorites(hotelId);

    return result.fold(
      (failure) {
        state = state.copyWith(error: failure.message);
        return false;
      },
      (_) {
        // Remove from favorites list
        final updatedFavorites = state.favoriteHotels
            .where((hotel) => hotel.id != hotelId)
            .toList();

        state = state.copyWith(
          favoriteHotels: updatedFavorites,
          error: null,
        );
        return true;
      },
    );
  }

  // Load favorite hotels
  Future<void> loadFavoriteHotels() async {
    final result = await _hotelRepository.getFavoriteHotels();

    result.fold(
      (failure) {
        state = state.copyWith(error: failure.message);
      },
      (favorites) {
        state = state.copyWith(
          favoriteHotels: favorites.cast<HotelModel>(),
          error: null,
        );
      },
    );
  }

  // Load featured hotels
  Future<void> loadFeaturedHotels() async {
    final result = await _hotelRepository.getFeaturedHotels();

    result.fold(
      (failure) {
        // Don't show error for featured hotels
      },
      (featured) {
        state = state.copyWith(
          featuredHotels: featured.cast<HotelModel>(),
        );
      },
    );
  }

  // Load nearby hotels
  Future<void> loadNearbyHotels(double lat, double lng) async {
    state = state.copyWith(isLoading: true, error: null);

    final result = await _hotelRepository.getNearbyHotels(lat, lng);

    result.fold(
      (failure) {
        state = state.copyWith(
          isLoading: false,
          error: failure.message,
        );
      },
      (hotels) {
        state = state.copyWith(
          hotels: hotels.cast<HotelModel>(),
          isLoading: false,
          error: null,
        );
      },
    );
  }

  // Clear error
  void clearError() {
    state = state.copyWith(error: null);
  }

  // Clear selected hotel
  void clearSelectedHotel() {
    state = state.copyWith(selectedHotel: null);
  }

  // Reset state
  void reset() {
    state = const HotelState();
    loadFeaturedHotels();
  }
}

// Hotel provider
final hotelProvider = StateNotifierProvider<HotelNotifier, HotelState>((ref) {
  final hotelRepository = ref.watch(hotelRepositoryProvider);
  return HotelNotifier(hotelRepository);
});

// Convenience providers
final hotelsListProvider = Provider<List<HotelModel>>((ref) {
  return ref.watch(hotelProvider).hotels;
});

final selectedHotelProvider = Provider<HotelModel?>((ref) {
  return ref.watch(hotelProvider).selectedHotel;
});

final hotelRoomsProvider = Provider<List<RoomTypeModel>>((ref) {
  return ref.watch(hotelProvider).rooms;
});

final favoriteHotelsProvider = Provider<List<HotelModel>>((ref) {
  return ref.watch(hotelProvider).favoriteHotels;
});

final featuredHotelsProvider = Provider<List<HotelModel>>((ref) {
  return ref.watch(hotelProvider).featuredHotels;
});

final isHotelLoadingProvider = Provider<bool>((ref) {
  return ref.watch(hotelProvider).isLoading;
});

final hotelErrorProvider = Provider<String?>((ref) {
  return ref.watch(hotelProvider).error;
});
