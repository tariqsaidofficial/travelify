import '../entities/product_entity.dart';

abstract class ProductRepositoryInterface {
  Future<List<ProductEntity>> getProducts({
    int page = 1,
    int limit = 20,
    String? categoryId,
    double? minPrice,
    double? maxPrice,
    String? sortBy,
    bool? inStock,
  });

  Future<List<ProductEntity>> searchProducts(
    String query, {
    int page = 1,
    int limit = 20,
  });

  Future<List<ProductEntity>> getProductsByCategory(
    String categoryId, {
    int page = 1,
    int limit = 20,
  });

  Future<ProductEntity> getProductById(String productId);

  Future<List<CategoryEntity>> getCategories();

  Future<CategoryEntity> getCategoryById(String categoryId);

  Future<List<ProductEntity>> getFeaturedProducts();

  Future<List<ProductEntity>> getRecommendedProducts(String userId);

  Future<List<ProductEntity>> getRelatedProducts(String productId);

  Future<List<ProductEntity>> getPopularProducts();

  Future<List<ProductEntity>> getNewArrivals();

  Future<List<ProductEntity>> getDiscountedProducts();

  // Cart operations
  Future<List<CartItemEntity>> getCartItems(String userId);

  Future<CartItemEntity> addToCart({
    required String userId,
    required String productId,
    required int quantity,
  });

  Future<CartItemEntity> updateCartItem({
    required String userId,
    required String productId,
    required int quantity,
  });

  Future<void> removeFromCart({
    required String userId,
    required String productId,
  });

  Future<void> clearCart(String userId);

  Future<double> getCartTotal(String userId);
}
