import 'package:equatable/equatable.dart';

class ProductModel extends Equatable {

  const ProductModel({
    required this.id,
    required this.sellerId,
    required this.name,
    required this.description,
    required this.price,
    required this.category,
    required this.images,
    required this.metadata,
    required this.isActive,
    required this.stockQuantity,
    required this.rating,
    required this.reviewCount,
    required this.createdAt,
    required this.updatedAt,
    this.categoryDetails,
  });

  factory ProductModel.fromJson(Map<String, dynamic> json) {
    return ProductModel(
      id: json['product_id'] ?? json['id'] ?? '',
      sellerId: json['seller_id'] ?? '',
      name: json['name'] ?? '',
      description: json['description'] ?? '',
      price: (json['price'] ?? 0.0).toDouble(),
      category: json['category'] ?? '',
      images: List<String>.from(json['images'] ?? []),
      metadata: Map<String, dynamic>.from(json['metadata'] ?? {}),
      isActive: json['is_active'] ?? true,
      stockQuantity: json['stock_quantity'] ?? 0,
      rating: (json['rating'] ?? 0.0).toDouble(),
      reviewCount: json['review_count'] ?? 0,
      createdAt: DateTime.parse(json['created_at'] ?? DateTime.now().toIso8601String()),
      updatedAt: DateTime.parse(json['updated_at'] ?? DateTime.now().toIso8601String()),
      categoryDetails: json['category_details'] != null 
          ? ProductCategoryModel.fromJson(json['category_details']) 
          : null,
    );
  }
  final String id;
  final String sellerId;
  final String name;
  final String description;
  final double price;
  final String category;
  final List<String> images;
  final Map<String, dynamic> metadata;
  final bool isActive;
  final int stockQuantity;
  final double rating;
  final int reviewCount;
  final DateTime createdAt;
  final DateTime updatedAt;
  final ProductCategoryModel? categoryDetails;

  String get mainImage => images.isNotEmpty ? images.first : '';
  String get priceText => '\$${price.toStringAsFixed(2)}';
  String get ratingText => rating.toStringAsFixed(1);
  bool get isInStock => stockQuantity > 0;
  bool get isDigital => metadata['is_digital'] == true;
  String? get downloadUrl => metadata['download_url'];
  int? get fileSizeBytes => metadata['file_size'];

  Map<String, dynamic> toJson() {
    return {
      'product_id': id,
      'seller_id': sellerId,
      'name': name,
      'description': description,
      'price': price,
      'category': category,
      'images': images,
      'metadata': metadata,
      'is_active': isActive,
      'stock_quantity': stockQuantity,
      'rating': rating,
      'review_count': reviewCount,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
      'category_details': categoryDetails?.toJson(),
    };
  }

  ProductModel copyWith({
    String? id,
    String? sellerId,
    String? name,
    String? description,
    double? price,
    String? category,
    List<String>? images,
    Map<String, dynamic>? metadata,
    bool? isActive,
    int? stockQuantity,
    double? rating,
    int? reviewCount,
    DateTime? createdAt,
    DateTime? updatedAt,
    ProductCategoryModel? categoryDetails,
  }) {
    return ProductModel(
      id: id ?? this.id,
      sellerId: sellerId ?? this.sellerId,
      name: name ?? this.name,
      description: description ?? this.description,
      price: price ?? this.price,
      category: category ?? this.category,
      images: images ?? this.images,
      metadata: metadata ?? this.metadata,
      isActive: isActive ?? this.isActive,
      stockQuantity: stockQuantity ?? this.stockQuantity,
      rating: rating ?? this.rating,
      reviewCount: reviewCount ?? this.reviewCount,
      createdAt: createdAt ?? this.createdAt,
      updatedAt: updatedAt ?? this.updatedAt,
      categoryDetails: categoryDetails ?? this.categoryDetails,
    );
  }

  @override
  List<Object?> get props => [
        id,
        sellerId,
        name,
        description,
        price,
        category,
        images,
        metadata,
        isActive,
        stockQuantity,
        rating,
        reviewCount,
        createdAt,
        updatedAt,
        categoryDetails,
      ];
}

class ProductCategoryModel extends Equatable {

  const ProductCategoryModel({
    required this.id,
    required this.name,
    required this.description,
    this.icon,
    this.parentId,
    required this.isActive,
    required this.createdAt,
    required this.updatedAt,
  });

  factory ProductCategoryModel.fromJson(Map<String, dynamic> json) {
    return ProductCategoryModel(
      id: json['category_id'] ?? json['id'] ?? '',
      name: json['name'] ?? '',
      description: json['description'] ?? '',
      icon: json['icon'],
      parentId: json['parent_id'],
      isActive: json['is_active'] ?? true,
      createdAt: DateTime.parse(json['created_at'] ?? DateTime.now().toIso8601String()),
      updatedAt: DateTime.parse(json['updated_at'] ?? DateTime.now().toIso8601String()),
    );
  }
  final String id;
  final String name;
  final String description;
  final String? icon;
  final String? parentId;
  final bool isActive;
  final DateTime createdAt;
  final DateTime updatedAt;

  Map<String, dynamic> toJson() {
    return {
      'category_id': id,
      'name': name,
      'description': description,
      'icon': icon,
      'parent_id': parentId,
      'is_active': isActive,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
    };
  }

  ProductCategoryModel copyWith({
    String? id,
    String? name,
    String? description,
    String? icon,
    String? parentId,
    bool? isActive,
    DateTime? createdAt,
    DateTime? updatedAt,
  }) {
    return ProductCategoryModel(
      id: id ?? this.id,
      name: name ?? this.name,
      description: description ?? this.description,
      icon: icon ?? this.icon,
      parentId: parentId ?? this.parentId,
      isActive: isActive ?? this.isActive,
      createdAt: createdAt ?? this.createdAt,
      updatedAt: updatedAt ?? this.updatedAt,
    );
  }

  @override
  List<Object?> get props => [
        id,
        name,
        description,
        icon,
        parentId,
        isActive,
        createdAt,
        updatedAt,
      ];
}

class OrderModel extends Equatable {

  const OrderModel({
    required this.id,
    required this.userId,
    required this.items,
    required this.totalAmount,
    required this.status,
    required this.paymentMethod,
    this.paymentId,
    required this.createdAt,
    required this.updatedAt,
  });

  factory OrderModel.fromJson(Map<String, dynamic> json) {
    return OrderModel(
      id: json['order_id'] ?? json['id'] ?? '',
      userId: json['user_id'] ?? '',
      items: (json['items'] as List? ?? [])
          .map((item) => OrderItemModel.fromJson(item))
          .toList(),
      totalAmount: (json['total_amount'] ?? 0.0).toDouble(),
      status: OrderStatus.fromString(json['status'] ?? 'PENDING'),
      paymentMethod: json['payment_method'] ?? '',
      paymentId: json['payment_id'],
      createdAt: DateTime.parse(json['created_at'] ?? DateTime.now().toIso8601String()),
      updatedAt: DateTime.parse(json['updated_at'] ?? DateTime.now().toIso8601String()),
    );
  }
  final String id;
  final String userId;
  final List<OrderItemModel> items;
  final double totalAmount;
  final OrderStatus status;
  final String paymentMethod;
  final String? paymentId;
  final DateTime createdAt;
  final DateTime updatedAt;

  int get totalItems => items.fold(0, (sum, item) => sum + item.quantity);
  
  String get statusText {
    switch (status) {
      case OrderStatus.pending:
        return 'Pending';
      case OrderStatus.processing:
        return 'Processing';
      case OrderStatus.completed:
        return 'Completed';
      case OrderStatus.cancelled:
        return 'Cancelled';
      case OrderStatus.refunded:
        return 'Refunded';
    }
  }

  Map<String, dynamic> toJson() {
    return {
      'order_id': id,
      'user_id': userId,
      'items': items.map((item) => item.toJson()).toList(),
      'total_amount': totalAmount,
      'status': status.value,
      'payment_method': paymentMethod,
      'payment_id': paymentId,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
    };
  }

  @override
  List<Object?> get props => [
        id,
        userId,
        items,
        totalAmount,
        status,
        paymentMethod,
        paymentId,
        createdAt,
        updatedAt,
      ];
}

class OrderItemModel extends Equatable {

  const OrderItemModel({
    required this.id,
    required this.orderId,
    required this.productId,
    required this.quantity,
    required this.price,
    this.product,
  });

  factory OrderItemModel.fromJson(Map<String, dynamic> json) {
    return OrderItemModel(
      id: json['item_id'] ?? json['id'] ?? '',
      orderId: json['order_id'] ?? '',
      productId: json['product_id'] ?? '',
      quantity: json['quantity'] ?? 1,
      price: (json['price'] ?? 0.0).toDouble(),
      product: json['product'] != null ? ProductModel.fromJson(json['product']) : null,
    );
  }
  final String id;
  final String orderId;
  final String productId;
  final int quantity;
  final double price;
  final ProductModel? product;

  double get totalPrice => price * quantity;

  Map<String, dynamic> toJson() {
    return {
      'item_id': id,
      'order_id': orderId,
      'product_id': productId,
      'quantity': quantity,
      'price': price,
      'product': product?.toJson(),
    };
  }

  @override
  List<Object?> get props => [id, orderId, productId, quantity, price, product];
}

enum OrderStatus {
  pending('PENDING'),
  processing('PROCESSING'),
  completed('COMPLETED'),
  cancelled('CANCELLED'),
  refunded('REFUNDED');

  const OrderStatus(this.value);
  final String value;

  static OrderStatus fromString(String value) {
    return OrderStatus.values.firstWhere(
      (status) => status.value == value,
      orElse: () => OrderStatus.pending,
    );
  }
}
