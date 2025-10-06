import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/product_model.dart';

// Cart item class
class CartItem {
  final ProductModel product;
  final int quantity;
  final DateTime addedAt;

  const CartItem({
    required this.product,
    required this.quantity,
    required this.addedAt,
  });

  CartItem copyWith({
    ProductModel? product,
    int? quantity,
    DateTime? addedAt,
  }) {
    return CartItem(
      product: product ?? this.product,
      quantity: quantity ?? this.quantity,
      addedAt: addedAt ?? this.addedAt,
    );
  }

  double get totalPrice => product.price * quantity;
}

// Cart state class
class CartState {
  final List<CartItem> items;
  final bool isLoading;
  final String? error;
  final String? promoCode;
  final double promoDiscount;

  const CartState({
    this.items = const [],
    this.isLoading = false,
    this.error,
    this.promoCode,
    this.promoDiscount = 0.0,
  });

  CartState copyWith({
    List<CartItem>? items,
    bool? isLoading,
    String? error,
    String? promoCode,
    double? promoDiscount,
  }) {
    return CartState(
      items: items ?? this.items,
      isLoading: isLoading ?? this.isLoading,
      error: error,
      promoCode: promoCode ?? this.promoCode,
      promoDiscount: promoDiscount ?? this.promoDiscount,
    );
  }

  // Computed properties
  int get totalItems => items.fold(0, (sum, item) => sum + item.quantity);
  
  double get subtotal => items.fold(0.0, (sum, item) => sum + item.totalPrice);
  
  double get discount => subtotal * (promoDiscount / 100);
  
  double get total => subtotal - discount;
  
  bool get isEmpty => items.isEmpty;
  
  bool get isNotEmpty => items.isNotEmpty;

  // Check if product is in cart
  bool containsProduct(String productId) {
    return items.any((item) => item.product.id == productId);
  }

  // Get quantity of specific product
  int getProductQuantity(String productId) {
    final item = items.firstWhere(
      (item) => item.product.id == productId,
      orElse: () => CartItem(
        product: ProductModel(
          id: '',
          sellerId: '',
          name: '',
          description: '',
          price: 0,
          category: '',
          images: const [],
          metadata: const {},
          isActive: false,
          stockQuantity: 0,
          rating: 0,
          reviewCount: 0,
          createdAt: DateTime.now(),
          updatedAt: DateTime.now(),
        ),
        quantity: 0,
        addedAt: DateTime.now(),
      ),
    );
    return item.quantity;
  }
}

// Cart notifier
class CartNotifier extends StateNotifier<CartState> {
  CartNotifier() : super(const CartState()) {
    _loadCartFromStorage();
  }

  // Load cart from local storage
  Future<void> _loadCartFromStorage() async {
    // TODO: Implement loading from local storage
    // For now, start with empty cart
  }

  // Save cart to local storage
  Future<void> _saveCartToStorage() async {
    // TODO: Implement saving to local storage
  }

  // Add item to cart
  void addToCart(ProductModel product, {int quantity = 1}) {
    if (quantity <= 0) return;

    final existingItemIndex = state.items.indexWhere(
      (item) => item.product.id == product.id,
    );

    List<CartItem> updatedItems;

    if (existingItemIndex >= 0) {
      // Update existing item
      final existingItem = state.items[existingItemIndex];
      final newQuantity = existingItem.quantity + quantity;
      
      // Check stock availability
      if (newQuantity > product.stockQuantity) {
        state = state.copyWith(
          error: 'Not enough stock available. Only ${product.stockQuantity} items left.',
        );
        return;
      }

      updatedItems = List.from(state.items);
      updatedItems[existingItemIndex] = existingItem.copyWith(quantity: newQuantity);
    } else {
      // Add new item
      if (quantity > product.stockQuantity) {
        state = state.copyWith(
          error: 'Not enough stock available. Only ${product.stockQuantity} items left.',
        );
        return;
      }

      final newItem = CartItem(
        product: product,
        quantity: quantity,
        addedAt: DateTime.now(),
      );
      updatedItems = [...state.items, newItem];
    }

    state = state.copyWith(
      items: updatedItems,
      error: null,
    );

    _saveCartToStorage();
  }

  // Remove item from cart
  void removeFromCart(String productId) {
    final updatedItems = state.items.where(
      (item) => item.product.id != productId,
    ).toList();

    state = state.copyWith(
      items: updatedItems,
      error: null,
    );

    _saveCartToStorage();
  }

  // Update item quantity
  void updateQuantity(String productId, int quantity) {
    if (quantity <= 0) {
      removeFromCart(productId);
      return;
    }

    final itemIndex = state.items.indexWhere(
      (item) => item.product.id == productId,
    );

    if (itemIndex < 0) return;

    final item = state.items[itemIndex];
    
    // Check stock availability
    if (quantity > item.product.stockQuantity) {
      state = state.copyWith(
        error: 'Not enough stock available. Only ${item.product.stockQuantity} items left.',
      );
      return;
    }

    final updatedItems = List<CartItem>.from(state.items);
    updatedItems[itemIndex] = item.copyWith(quantity: quantity);

    state = state.copyWith(
      items: updatedItems,
      error: null,
    );

    _saveCartToStorage();
  }

  // Increase quantity
  void increaseQuantity(String productId) {
    final item = state.items.firstWhere(
      (item) => item.product.id == productId,
      orElse: () => CartItem(
        product: ProductModel(
          id: '',
          sellerId: '',
          name: '',
          description: '',
          price: 0,
          category: '',
          images: const [],
          metadata: const {},
          isActive: false,
          stockQuantity: 0,
          rating: 0,
          reviewCount: 0,
          createdAt: DateTime.now(),
          updatedAt: DateTime.now(),
        ),
        quantity: 0,
        addedAt: DateTime.now(),
      ),
    );

    if (item.product.id.isEmpty) return;

    updateQuantity(productId, item.quantity + 1);
  }

  // Decrease quantity
  void decreaseQuantity(String productId) {
    final item = state.items.firstWhere(
      (item) => item.product.id == productId,
      orElse: () => CartItem(
        product: ProductModel(
          id: '',
          sellerId: '',
          name: '',
          description: '',
          price: 0,
          category: '',
          images: const [],
          metadata: const {},
          isActive: false,
          stockQuantity: 0,
          rating: 0,
          reviewCount: 0,
          createdAt: DateTime.now(),
          updatedAt: DateTime.now(),
        ),
        quantity: 0,
        addedAt: DateTime.now(),
      ),
    );

    if (item.product.id.isEmpty) return;

    updateQuantity(productId, item.quantity - 1);
  }

  // Clear cart
  void clearCart() {
    state = state.copyWith(
      items: [],
      promoCode: null,
      promoDiscount: 0.0,
      error: null,
    );

    _saveCartToStorage();
  }

  // Apply promo code
  Future<bool> applyPromoCode(String code) async {
    state = state.copyWith(isLoading: true, error: null);

    try {
      // Simulate API call to validate promo code
      await Future.delayed(const Duration(seconds: 1));

      // Mock promo codes
      final promoCodes = {
        'SAVE10': 10.0,
        'SAVE20': 20.0,
        'WELCOME': 15.0,
        'FIRST': 25.0,
      };

      final discount = promoCodes[code.toUpperCase()];

      if (discount != null) {
        state = state.copyWith(
          promoCode: code.toUpperCase(),
          promoDiscount: discount,
          isLoading: false,
          error: null,
        );
        return true;
      } else {
        state = state.copyWith(
          isLoading: false,
          error: 'Invalid promo code',
        );
        return false;
      }
    } catch (e) {
      state = state.copyWith(
        isLoading: false,
        error: 'Failed to apply promo code',
      );
      return false;
    }
  }

  // Remove promo code
  void removePromoCode() {
    state = state.copyWith(
      promoCode: null,
      promoDiscount: 0.0,
      error: null,
    );
  }

  // Create order from cart
  Future<bool> createOrder() async {
    if (state.isEmpty) {
      state = state.copyWith(error: 'Cart is empty');
      return false;
    }

    state = state.copyWith(isLoading: true, error: null);

    try {
      // Simulate API call to create order
      await Future.delayed(const Duration(seconds: 2));

      // Create order data
      final orderData = {
        'items': state.items.map((item) => {
          'product_id': item.product.id,
          'quantity': item.quantity,
          'price': item.product.price,
        }).toList(),
        'subtotal': state.subtotal,
        'discount': state.discount,
        'total': state.total,
        'promo_code': state.promoCode,
      };

      // Clear cart after successful order
      state = state.copyWith(
        items: [],
        promoCode: null,
        promoDiscount: 0.0,
        isLoading: false,
        error: null,
      );

      _saveCartToStorage();
      return true;
    } catch (e) {
      state = state.copyWith(
        isLoading: false,
        error: 'Failed to create order',
      );
      return false;
    }
  }

  // Clear error
  void clearError() {
    state = state.copyWith(error: null);
  }

  // Check if cart has digital products only
  bool get hasDigitalProductsOnly {
    return state.items.every((item) => item.product.isDigital);
  }

  // Check if cart has physical products
  bool get hasPhysicalProducts {
    return state.items.any((item) => !item.product.isDigital);
  }

  // Get cart summary
  Map<String, dynamic> getCartSummary() {
    return {
      'totalItems': state.totalItems,
      'subtotal': state.subtotal,
      'discount': state.discount,
      'total': state.total,
      'promoCode': state.promoCode,
      'hasDigitalOnly': hasDigitalProductsOnly,
      'hasPhysical': hasPhysicalProducts,
    };
  }
}

// Cart provider
final cartProvider = StateNotifierProvider<CartNotifier, CartState>((ref) {
  return CartNotifier();
});

// Convenience providers
final cartItemsProvider = Provider<List<CartItem>>((ref) {
  return ref.watch(cartProvider).items;
});

final cartTotalItemsProvider = Provider<int>((ref) {
  return ref.watch(cartProvider).totalItems;
});

final cartSubtotalProvider = Provider<double>((ref) {
  return ref.watch(cartProvider).subtotal;
});

final cartTotalProvider = Provider<double>((ref) {
  return ref.watch(cartProvider).total;
});

final cartIsEmptyProvider = Provider<bool>((ref) {
  return ref.watch(cartProvider).isEmpty;
});

final cartIsLoadingProvider = Provider<bool>((ref) {
  return ref.watch(cartProvider).isLoading;
});

final cartErrorProvider = Provider<String?>((ref) {
  return ref.watch(cartProvider).error;
});

final cartHasPromoProvider = Provider<bool>((ref) {
  return ref.watch(cartProvider).promoCode != null;
});

// Provider to check if specific product is in cart
final productInCartProvider = Provider.family<bool, String>((ref, productId) {
  return ref.watch(cartProvider).containsProduct(productId);
});

// Provider to get quantity of specific product in cart
final productQuantityInCartProvider = Provider.family<int, String>((ref, productId) {
  return ref.watch(cartProvider).getProductQuantity(productId);
});
