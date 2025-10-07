import '../entities/product_entity.dart';
import '../repositories/product_repository_interface.dart';

class GetProductsUseCase {

  GetProductsUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<List<ProductEntity>> call({
    int page = 1,
    int limit = 20,
    String? categoryId,
    double? minPrice,
    double? maxPrice,
    String? sortBy,
    bool? inStock,
  }) async {
    if (minPrice != null && minPrice < 0) {
      throw ArgumentError('Minimum price cannot be negative');
    }
    if (maxPrice != null && maxPrice < 0) {
      throw ArgumentError('Maximum price cannot be negative');
    }
    if (minPrice != null && maxPrice != null && minPrice > maxPrice) {
      throw ArgumentError('Minimum price cannot be greater than maximum price');
    }

    return repository.getProducts(
      page: page,
      limit: limit,
      categoryId: categoryId,
      minPrice: minPrice,
      maxPrice: maxPrice,
      sortBy: sortBy,
      inStock: inStock,
    );
  }
}

class SearchProductsUseCase {

  SearchProductsUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<List<ProductEntity>> call(
    String query, {
    int page = 1,
    int limit = 20,
  }) async {
    if (query.trim().isEmpty) {
      throw ArgumentError('Search query cannot be empty');
    }
    return repository.searchProducts(query, page: page, limit: limit);
  }
}

class GetProductsByCategory UseCase {
  final ProductRepositoryInterface repository;

  GetProductsByCategoryUseCase(this.repository);

  Future<List<ProductEntity>> call(
    String categoryId, {
    int page = 1,
    int limit = 20,
  }) async {
    if (categoryId.trim().isEmpty) {
      throw ArgumentError('Category ID cannot be empty');
    }
    return repository.getProductsByCategory(
      categoryId,
      page: page,
      limit: limit,
    );
  }
}

class GetProductByIdUseCase {

  GetProductByIdUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<ProductEntity> call(String productId) async {
    if (productId.trim().isEmpty) {
      throw ArgumentError('Product ID cannot be empty');
    }
    return repository.getProductById(productId);
  }
}

class GetCategoriesUseCase {

  GetCategoriesUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<List<CategoryEntity>> call() async {
    return repository.getCategories();
  }
}

class GetFeaturedProductsUseCase {

  GetFeaturedProductsUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<List<ProductEntity>> call() async {
    return repository.getFeaturedProducts();
  }
}

class GetRecommendedProductsUseCase {

  GetRecommendedProductsUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<List<ProductEntity>> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.getRecommendedProducts(userId);
  }
}

class AddToCartUseCase {

  AddToCartUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<CartItemEntity> call({
    required String userId,
    required String productId,
    required int quantity,
  }) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    if (productId.trim().isEmpty) {
      throw ArgumentError('Product ID cannot be empty');
    }
    if (quantity <= 0) {
      throw ArgumentError('Quantity must be positive');
    }

    // Check if product exists and is available
    final product = await repository.getProductById(productId);
    if (!product.isAvailable) {
      throw StateError('Product is not available');
    }
    if (!product.isInStock) {
      throw StateError('Product is out of stock');
    }
    if (product.stockQuantity < quantity) {
      throw StateError('Insufficient stock. Available: ${product.stockQuantity}');
    }

    return repository.addToCart(
      userId: userId,
      productId: productId,
      quantity: quantity,
    );
  }
}

class UpdateCartItemUseCase {

  UpdateCartItemUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<CartItemEntity> call({
    required String userId,
    required String productId,
    required int quantity,
  }) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    if (productId.trim().isEmpty) {
      throw ArgumentError('Product ID cannot be empty');
    }
    if (quantity <= 0) {
      throw ArgumentError('Quantity must be positive');
    }

    // Check stock availability
    final product = await repository.getProductById(productId);
    if (product.stockQuantity < quantity) {
      throw StateError('Insufficient stock. Available: ${product.stockQuantity}');
    }

    return repository.updateCartItem(
      userId: userId,
      productId: productId,
      quantity: quantity,
    );
  }
}

class RemoveFromCartUseCase {

  RemoveFromCartUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<void> call({
    required String userId,
    required String productId,
  }) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    if (productId.trim().isEmpty) {
      throw ArgumentError('Product ID cannot be empty');
    }

    return repository.removeFromCart(
      userId: userId,
      productId: productId,
    );
  }
}

class GetCartItemsUseCase {

  GetCartItemsUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<List<CartItemEntity>> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.getCartItems(userId);
  }
}

class ClearCartUseCase {

  ClearCartUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<void> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.clearCart(userId);
  }
}

class GetCartTotalUseCase {

  GetCartTotalUseCase(this.repository);
  final ProductRepositoryInterface repository;

  Future<double> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return repository.getCartTotal(userId);
  }
}
