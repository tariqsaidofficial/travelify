import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../models/product_model.dart';
import '../services/api_service.dart';
import '../../core/errors/exceptions.dart';

abstract class ProductRepository {
  Future<List<ProductModel>> getProducts({int page = 1, int limit = 20});
  Future<List<ProductModel>> searchProducts(String query, {int page = 1, int limit = 20});
  Future<List<ProductModel>> getProductsByCategory(String categoryId, {int page = 1, int limit = 20});
  Future<ProductModel> getProductById(String productId);
  Future<List<CategoryModel>> getCategories();
  Future<List<ProductModel>> getFeaturedProducts();
  Future<List<ProductModel>> getRecommendedProducts(String userId);
}

class ProductRepositoryImpl implements ProductRepository {
  final ApiService _apiService;

  ProductRepositoryImpl(this._apiService);

  @override
  Future<List<ProductModel>> getProducts({int page = 1, int limit = 20}) async {
    try {
      final response = await _apiService.get(
        '/products/',
        queryParameters: {
          'page': page,
          'limit': limit,
        },
      );
      final List<dynamic> productsJson = response.data['results'];
      return productsJson.map((json) => ProductModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to fetch products: ${e.toString()}');
    }
  }

  @override
  Future<List<ProductModel>> searchProducts(String query, {int page = 1, int limit = 20}) async {
    try {
      final response = await _apiService.get(
        '/products/search/',
        queryParameters: {
          'q': query,
          'page': page,
          'limit': limit,
        },
      );
      final List<dynamic> productsJson = response.data['results'];
      return productsJson.map((json) => ProductModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to search products: ${e.toString()}');
    }
  }

  @override
  Future<List<ProductModel>> getProductsByCategory(String categoryId, {int page = 1, int limit = 20}) async {
    try {
      final response = await _apiService.get(
        '/products/category/$categoryId/',
        queryParameters: {
          'page': page,
          'limit': limit,
        },
      );
      final List<dynamic> productsJson = response.data['results'];
      return productsJson.map((json) => ProductModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to fetch products by category: ${e.toString()}');
    }
  }

  @override
  Future<ProductModel> getProductById(String productId) async {
    try {
      final response = await _apiService.get('/products/$productId/');
      return ProductModel.fromJson(response.data);
    } catch (e) {
      throw ServerException('Failed to fetch product: ${e.toString()}');
    }
  }

  @override
  Future<List<CategoryModel>> getCategories() async {
    try {
      final response = await _apiService.get('/products/categories/');
      final List<dynamic> categoriesJson = response.data['results'];
      return categoriesJson.map((json) => CategoryModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to fetch categories: ${e.toString()}');
    }
  }

  @override
  Future<List<ProductModel>> getFeaturedProducts() async {
    try {
      final response = await _apiService.get('/products/featured/');
      final List<dynamic> productsJson = response.data['results'];
      return productsJson.map((json) => ProductModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to fetch featured products: ${e.toString()}');
    }
  }

  @override
  Future<List<ProductModel>> getRecommendedProducts(String userId) async {
    try {
      final response = await _apiService.get('/products/recommended/$userId/');
      final List<dynamic> productsJson = response.data['results'];
      return productsJson.map((json) => ProductModel.fromJson(json)).toList();
    } catch (e) {
      throw ServerException('Failed to fetch recommended products: ${e.toString()}');
    }
  }
}

// Provider
final productRepositoryProvider = Provider<ProductRepository>((ref) {
  final apiService = ref.read(apiServiceProvider);
  return ProductRepositoryImpl(apiService);
});
