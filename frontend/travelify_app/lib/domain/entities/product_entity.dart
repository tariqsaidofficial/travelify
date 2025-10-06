import 'package:equatable/equatable.dart';

class ProductEntity extends Equatable {
  final String id;
  final String name;
  final String description;
  final double price;
  final String categoryId;
  final List<String> images;
  final bool isAvailable;
  final int stockQuantity;
  final double rating;
  final int reviewCount;
  final Map<String, dynamic>? specifications;
  final List<String> tags;
  final DateTime createdAt;
  final DateTime? updatedAt;

  const ProductEntity({
    required this.id,
    required this.name,
    required this.description,
    required this.price,
    required this.categoryId,
    required this.images,
    required this.isAvailable,
    required this.stockQuantity,
    required this.rating,
    required this.reviewCount,
    this.specifications,
    required this.tags,
    required this.createdAt,
    this.updatedAt,
  });

  // Computed properties
  String get mainImage => images.isNotEmpty ? images.first : '';
  bool get isInStock => stockQuantity > 0;
  bool get isLowStock => stockQuantity <= 5 && stockQuantity > 0;
  bool get isOutOfStock => stockQuantity == 0;
  bool get hasDiscount => false; // Can be extended for discount logic
  String get formattedPrice => '\$${price.toStringAsFixed(2)}';

  @override
  List<Object?> get props => [
        id,
        name,
        description,
        price,
        categoryId,
        images,
        isAvailable,
        stockQuantity,
        rating,
        reviewCount,
        specifications,
        tags,
        createdAt,
        updatedAt,
      ];
}

class CategoryEntity extends Equatable {
  final String id;
  final String name;
  final String description;
  final String iconUrl;
  final String? parentId;
  final bool isActive;
  final int sortOrder;

  const CategoryEntity({
    required this.id,
    required this.name,
    required this.description,
    required this.iconUrl,
    this.parentId,
    required this.isActive,
    required this.sortOrder,
  });

  bool get isParentCategory => parentId == null;
  bool get isSubCategory => parentId != null;

  @override
  List<Object?> get props => [
        id,
        name,
        description,
        iconUrl,
        parentId,
        isActive,
        sortOrder,
      ];
}

class CartItemEntity extends Equatable {
  final String productId;
  final int quantity;
  final double unitPrice;
  final DateTime addedAt;

  const CartItemEntity({
    required this.productId,
    required this.quantity,
    required this.unitPrice,
    required this.addedAt,
  });

  double get totalPrice => unitPrice * quantity;

  @override
  List<Object?> get props => [
        productId,
        quantity,
        unitPrice,
        addedAt,
      ];
}
