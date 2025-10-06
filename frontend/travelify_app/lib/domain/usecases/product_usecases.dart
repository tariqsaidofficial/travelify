import '../entities/product_entity.dart';
import '../repositories/product_repository_interface.dart';

class GetProductsUseCase {
  final ProductRepositoryInterface repository;

  GetProductsUseCase(this.repository);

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

    return await repository.getProducts(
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
  final ProductRepositoryInterface repository;

  SearchProductsUseCase(this.repository);

  Future<List<ProductEntity>> call(
    String query, {
    int page = 1,
    int limit = 20,
  }) async {
    if (query.trim().isEmpty) {
      throw ArgumentError('Search query cannot be empty');
    }
    return await repository.searchProducts(query, page: page, limit: limit);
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
    return await repository.getProductsByCategory(
      categoryId,
      page: page,
      limit: limit,
    );
  }
}

class GetProductByIdUseCase {
  final ProductRepositoryInterface repository;

  GetProductByIdUseCase(this.repository);

  Future<ProductEntity> call(String productId) async {
    if (productId.trim().isEmpty) {
      throw ArgumentError('Product ID cannot be empty');
    }
    return await repository.getProductById(productId);
  }
}

class GetCategoriesUseCase {
  final ProductRepositoryInterface repository;

  GetCategoriesUseCase(this.repository);

  Future<List<CategoryEntity>> call() async {
    return await repository.getCategories();
  }
}

class GetFeaturedProductsUseCase {
  final ProductRepositoryInterface repository;

  GetFeaturedProductsUseCase(this.repository);

  Future<List<ProductEntity>> call() async {
    return await repository.getFeaturedProducts();
  }
}

class GetRecommendedProductsUseCase {
  final ProductRepositoryInterface repository;

  GetRecommendedProductsUseCase(this.repository);

  Future<List<ProductEntity>> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return await repository.getRecommendedProducts(userId);
  }
}

class AddToCartUseCase {
  final ProductRepositoryInterface repository;

  AddToCartUseCase(this.repository);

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

    return await repository.addToCart(
      userId: userId,
      productId: productId,
      quantity: quantity,
    );
  }
}

class UpdateCartItemUseCase {
  final ProductRepositoryInterface repository;

  UpdateCartItemUseCase(this.repository);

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

    return await repository.updateCartItem(
      userId: userId,
      productId: productId,
      quantity: quantity,
    );
  }
}

class RemoveFromCartUseCase {
  final ProductRepositoryInterface repository;

  RemoveFromCartUseCase(this.repository);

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

    return await repository.removeFromCart(
      userId: userId,
      productId: productId,
    );
  }
}

class GetCartItemsUseCase {
  final ProductRepositoryInterface repository;

  GetCartItemsUseCase(this.repository);

  Future<List<CartItemEntity>> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return await repository.getCartItems(userId);
  }
}

class ClearCartUseCase {
  final ProductRepositoryInterface repository;

  ClearCartUseCase(this.repository);

  Future<void> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return await repository.clearCart(userId);
  }
}

class GetCartTotalUseCase {
  final ProductRepositoryInterface repository;

  GetCartTotalUseCase(this.repository);

  Future<double> call(String userId) async {
    if (userId.trim().isEmpty) {
      throw ArgumentError('User ID cannot be empty');
    }
    return await repository.getCartTotal(userId);
  }
}
