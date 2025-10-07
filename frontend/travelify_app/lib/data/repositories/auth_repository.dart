import 'package:dartz/dartz.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../../core/constants/api_endpoints.dart';
import '../../core/errors/exceptions.dart';
import '../../core/errors/failures.dart';
import '../../core/network/api_client.dart';
import '../../core/network/network_info.dart';
import '../models/user_model.dart';
import '../services/storage_service.dart';

abstract class AuthRepository {
  Future<Either<Failure, UserModel>> login(String email, String password);
  Future<Either<Failure, UserModel>> register(Map<String, dynamic> userData);
  Future<Either<Failure, void>> logout();
  Future<Either<Failure, UserModel>> getCurrentUser();
  Future<Either<Failure, void>> forgotPassword(String email);
  Future<Either<Failure, void>> resetPassword(String token, String newPassword);
  Future<Either<Failure, UserModel>> updateProfile(Map<String, dynamic> userData);
  Future<Either<Failure, void>> changePassword(String currentPassword, String newPassword);
  Future<Either<Failure, void>> verifyEmail(String token);
  Future<bool> isLoggedIn();
  Future<String?> getAuthToken();
}

class AuthRepositoryImpl implements AuthRepository {

  AuthRepositoryImpl({
    required ApiClient apiClient,
    required NetworkInfo networkInfo,
    required StorageService storageService,
  })  : _apiClient = apiClient,
        _networkInfo = networkInfo,
        _storageService = storageService;
  final ApiClient _apiClient;
  final NetworkInfo _networkInfo;
  final StorageService _storageService;

  @override
  Future<Either<Failure, UserModel>> login(String email, String password) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.post(
        ApiEndpoints.login,
        data: {
          'email': email,
          'password': password,
        },
      );

      if (response.statusCode == 200) {
        final data = response.data;
        final user = UserModel.fromJson(data['user']);
        final accessToken = data['access'];
        final refreshToken = data['refresh'];

        // Store tokens
        await _apiClient.setAuthToken(accessToken);
        await _apiClient.setRefreshToken(refreshToken);
        
        // Store user data
        await _storageService.storeUser(user);
        await _storageService.setBool('is_logged_in', true);

        return Right(user);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Login failed'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, UserModel>> register(Map<String, dynamic> userData) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.post(
        ApiEndpoints.register,
        data: userData,
      );

      if (response.statusCode == 201) {
        final data = response.data;
        final user = UserModel.fromJson(data['user']);
        final accessToken = data['access'];
        final refreshToken = data['refresh'];

        // Store tokens
        await _apiClient.setAuthToken(accessToken);
        await _apiClient.setRefreshToken(refreshToken);
        
        // Store user data
        await _storageService.storeUser(user);
        await _storageService.setBool('is_logged_in', true);

        return Right(user);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Registration failed'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, void>> logout() async {
    try {
      // Try to logout from server
      if (await _networkInfo.isConnected) {
        await _apiClient.post(ApiEndpoints.logout);
      }
    } catch (e) {
      // Continue with local logout even if server logout fails
    }

    try {
      // Clear local data
      await _apiClient.clearAuthTokens();
      await _storageService.clearUser();
      await _storageService.setBool('is_logged_in', false);
      
      return const Right(null);
    } catch (e) {
      return const Left(StorageFailure('Failed to clear local data'));
    }
  }

  @override
  Future<Either<Failure, UserModel>> getCurrentUser() async {
    try {
      // Try to get user from local storage first
      final cachedUser = await _storageService.getUser();
      if (cachedUser != null) {
        return Right(cachedUser);
      }

      // If not cached, fetch from server
      if (!await _networkInfo.isConnected) {
        return const Left(NetworkFailure('No internet connection'));
      }

      final response = await _apiClient.get(ApiEndpoints.profile);
      
      if (response.statusCode == 200) {
        final user = UserModel.fromJson(response.data);
        await _storageService.storeUser(user);
        return Right(user);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to get user'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, void>> forgotPassword(String email) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.post(
        ApiEndpoints.resetPassword,
        data: {'email': email},
      );

      if (response.statusCode == 200) {
        return const Right(null);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to send reset email'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, void>> resetPassword(String token, String newPassword) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.post(
        ApiEndpoints.resetPassword,
        data: {
          'token': token,
          'new_password': newPassword,
        },
      );

      if (response.statusCode == 200) {
        return const Right(null);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to reset password'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, UserModel>> updateProfile(Map<String, dynamic> userData) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.put(
        ApiEndpoints.profile,
        data: userData,
      );

      if (response.statusCode == 200) {
        final user = UserModel.fromJson(response.data);
        await _storageService.storeUser(user);
        return Right(user);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to update profile'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, void>> changePassword(String currentPassword, String newPassword) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.put(
        '${ApiEndpoints.profile}/change-password/',
        data: {
          'current_password': currentPassword,
          'new_password': newPassword,
        },
      );

      if (response.statusCode == 200) {
        return const Right(null);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to change password'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<Either<Failure, void>> verifyEmail(String token) async {
    if (!await _networkInfo.isConnected) {
      return const Left(NetworkFailure('No internet connection'));
    }

    try {
      final response = await _apiClient.post(
        ApiEndpoints.verifyEmail,
        data: {'token': token},
      );

      if (response.statusCode == 200) {
        return const Right(null);
      } else {
        return Left(ServerFailure(response.data['message'] ?? 'Failed to verify email'));
      }
    } on AppException catch (e) {
      return Left(_mapExceptionToFailure(e));
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }

  @override
  Future<bool> isLoggedIn() async {
    try {
      final isLoggedIn = await _storageService.getBool('is_logged_in') ?? false;
      final token = await getAuthToken();
      return isLoggedIn && token != null;
    } catch (e) {
      return false;
    }
  }

  @override
  Future<String?> getAuthToken() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      return prefs.getString('auth_token');
    } catch (e) {
      return null;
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
