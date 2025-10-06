"""
Commerce Serializers - API serialization for commerce models
"""
from rest_framework import serializers
from decimal import Decimal
from django.utils.translation import gettext_lazy as _
from django.db import models
from .models import ProductCategory, DigitalProduct, Order, OrderItem, ProductReview


class ProductCategorySerializer(serializers.ModelSerializer):
    """Serializer for ProductCategory model"""
    products_count = serializers.SerializerMethodField()
    
    class Meta:
        model = ProductCategory
        fields = [
            'id', 'name', 'description', 'is_active', 'products_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_products_count(self, obj):
        """Get count of active products in this category"""
        return obj.products.filter(status='ACTIVE').count()


class DigitalProductSerializer(serializers.ModelSerializer):
    """Serializer for DigitalProduct model"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    seller_name = serializers.CharField(source='seller.get_full_name', read_only=True)
    seller_email = serializers.CharField(source='seller.email', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    product_type_display = serializers.CharField(source='get_product_type_display', read_only=True)
    average_rating = serializers.SerializerMethodField()
    reviews_count = serializers.SerializerMethodField()
    is_in_stock = serializers.SerializerMethodField()
    
    class Meta:
        model = DigitalProduct
        fields = [
            'id', 'name', 'description', 'category', 'category_name',
            'seller', 'seller_name', 'seller_email', 'product_type', 'product_type_display',
            'price', 'discount_price', 'stock_quantity', 'unlimited_stock', 'is_in_stock',
            'status', 'status_display', 'is_featured', 'images', 'download_files',
            'preview_url', 'average_rating', 'reviews_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'seller', 'created_at', 'updated_at']
    
    def get_average_rating(self, obj):
        """Get average rating for this product"""
        avg = obj.reviews.filter(is_approved=True).aggregate(
            avg_rating=models.Avg('rating')
        )['avg_rating']
        return round(avg, 2) if avg else 0.0
    
    def get_reviews_count(self, obj):
        """Get count of approved reviews"""
        return obj.reviews.filter(is_approved=True).count()
    
    def get_is_in_stock(self, obj):
        """Check if product is in stock"""
        return obj.unlimited_stock or obj.stock_quantity > 0
    
    def validate_price(self, value):
        """Validate price is positive"""
        if value <= 0:
            raise serializers.ValidationError(_("Price must be positive"))
        return value
    
    def validate_discount_price(self, value):
        """Validate discount price"""
        if value is not None and value <= 0:
            raise serializers.ValidationError(_("Discount price must be positive"))
        return value
    
    def validate(self, data):
        """Validate product data"""
        price = data.get('price')
        discount_price = data.get('discount_price')
        
        if discount_price and price and discount_price >= price:
            raise serializers.ValidationError(_("Discount price must be less than regular price"))
        
        unlimited_stock = data.get('unlimited_stock', False)
        stock_quantity = data.get('stock_quantity', 0)
        
        if not unlimited_stock and stock_quantity < 0:
            raise serializers.ValidationError(_("Stock quantity cannot be negative"))
        
        return data


class DigitalProductListSerializer(serializers.ModelSerializer):
    """Simplified serializer for product lists"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    seller_name = serializers.CharField(source='seller.get_full_name', read_only=True)
    average_rating = serializers.SerializerMethodField()
    reviews_count = serializers.SerializerMethodField()
    final_price = serializers.SerializerMethodField()
    
    class Meta:
        model = DigitalProduct
        fields = [
            'id', 'name', 'category_name', 'seller_name', 'price', 'discount_price',
            'final_price', 'is_featured', 'images', 'average_rating', 'reviews_count',
            'created_at'
        ]
    
    def get_average_rating(self, obj):
        """Get average rating for this product"""
        avg = obj.reviews.filter(is_approved=True).aggregate(
            avg_rating=models.Avg('rating')
        )['avg_rating']
        return round(avg, 2) if avg else 0.0
    
    def get_reviews_count(self, obj):
        """Get count of approved reviews"""
        return obj.reviews.filter(is_approved=True).count()
    
    def get_final_price(self, obj):
        """Get final price (discount price if available, otherwise regular price)"""
        return obj.discount_price if obj.discount_price else obj.price


class OrderItemSerializer(serializers.ModelSerializer):
    """Serializer for OrderItem model"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_image = serializers.SerializerMethodField()
    
    class Meta:
        model = OrderItem
        fields = [
            'id', 'product', 'product_name', 'product_image', 'quantity',
            'unit_price', 'total_price'
        ]
        read_only_fields = ['id', 'unit_price', 'total_price']
    
    def get_product_image(self, obj):
        """Get first product image"""
        if obj.product.images:
            images = obj.product.images
            if isinstance(images, list) and images:
                return images[0]
            elif isinstance(images, str):
                return images
        return None


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for Order model"""
    user_email = serializers.CharField(source='user.email', read_only=True)
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    items = OrderItemSerializer(many=True, read_only=True)
    items_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'user', 'user_email', 'user_name',
            'status', 'status_display', 'total_amount', 'discount_amount',
            'final_amount', 'currency', 'payment_status', 'notes',
            'items', 'items_count', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'order_number', 'total_amount', 'final_amount',
            'created_at', 'updated_at'
        ]
    
    def get_items_count(self, obj):
        """Get total number of items in order"""
        return obj.items.aggregate(
            total_quantity=models.Sum('quantity')
        )['total_quantity'] or 0


class OrderCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating orders"""
    items = serializers.ListField(
        child=serializers.DictField(),
        write_only=True,
        help_text="List of items: [{'product_id': 'uuid', 'quantity': 1}, ...]"
    )
    
    class Meta:
        model = Order
        fields = ['user', 'currency', 'discount_amount', 'notes', 'items']
    
    def validate_items(self, value):
        """Validate order items"""
        if not value:
            raise serializers.ValidationError(_("Order must have at least one item"))
        
        for item in value:
            if 'product_id' not in item or 'quantity' not in item:
                raise serializers.ValidationError(_("Each item must have product_id and quantity"))
            
            quantity = item['quantity']
            if not isinstance(quantity, int) or quantity <= 0:
                raise serializers.ValidationError(_("Quantity must be a positive integer"))
            
            # Validate product exists and is available
            try:
                product = DigitalProduct.objects.get(
                    id=item['product_id'],
                    status='ACTIVE'
                )
                
                # Check stock
                if not product.unlimited_stock and product.stock_quantity < quantity:
                    raise serializers.ValidationError(
                        _("Insufficient stock for product: {}").format(product.name)
                    )
                
            except DigitalProduct.DoesNotExist:
                raise serializers.ValidationError(_("Invalid product ID: {}").format(item['product_id']))
        
        return value
    
    def create(self, validated_data):
        """Create order with items"""
        items_data = validated_data.pop('items')
        
        # Generate order number
        import uuid
        validated_data['order_number'] = f"ORD_{uuid.uuid4().hex[:12].upper()}"
        
        # Create order
        order = Order.objects.create(**validated_data)
        
        # Create order items and calculate totals
        total_amount = Decimal('0.00')
        
        for item_data in items_data:
            product = DigitalProduct.objects.get(id=item_data['product_id'])
            quantity = item_data['quantity']
            unit_price = product.discount_price if product.discount_price else product.price
            
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                unit_price=unit_price,
                total_price=unit_price * quantity
            )
            
            total_amount += unit_price * quantity
            
            # Update stock if not unlimited
            if not product.unlimited_stock:
                product.stock_quantity -= quantity
                product.save()
        
        # Update order totals
        order.total_amount = total_amount
        order.final_amount = total_amount - (validated_data.get('discount_amount', Decimal('0.00')))
        order.save()
        
        return order


class ProductReviewSerializer(serializers.ModelSerializer):
    """Serializer for ProductReview model"""
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = ProductReview
        fields = [
            'id', 'product', 'product_name', 'user', 'user_name', 'user_email',
            'rating', 'title', 'comment', 'is_approved', 'is_verified_purchase',
            'helpful_count', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'is_approved', 'is_verified_purchase', 'helpful_count',
            'created_at', 'updated_at'
        ]
    
    def validate_rating(self, value):
        """Validate rating is between 1 and 5"""
        if value < 1 or value > 5:
            raise serializers.ValidationError(_("Rating must be between 1 and 5"))
        return value
    
    def validate(self, data):
        """Validate review data"""
        user = data.get('user')
        product = data.get('product')
        
        # Check if user has already reviewed this product
        if user and product:
            existing_review = ProductReview.objects.filter(
                user=user, product=product
            ).exclude(id=self.instance.id if self.instance else None)
            
            if existing_review.exists():
                raise serializers.ValidationError(_("You have already reviewed this product"))
        
        return data


class ProductAnalyticsSerializer(serializers.Serializer):
    """Serializer for product analytics data"""
    total_products = serializers.IntegerField()
    active_products = serializers.IntegerField()
    total_sales = serializers.DecimalField(max_digits=20, decimal_places=2)
    total_orders = serializers.IntegerField()
    average_order_value = serializers.DecimalField(max_digits=20, decimal_places=2)
    top_selling_products = serializers.ListField()
    category_breakdown = serializers.DictField()
    monthly_sales = serializers.ListField()
    revenue_by_seller = serializers.DictField()


class ProductSearchSerializer(serializers.Serializer):
    """Serializer for product search parameters"""
    query = serializers.CharField(required=False, allow_blank=True)
    category = serializers.UUIDField(required=False)
    min_price = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    max_price = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    rating = serializers.IntegerField(min_value=1, max_value=5, required=False)
    is_featured = serializers.BooleanField(required=False)
    seller = serializers.UUIDField(required=False)
    sort_by = serializers.ChoiceField(
        choices=[
            'name', '-name', 'price', '-price', 'created_at', '-created_at',
            'rating', '-rating', 'popularity', '-popularity'
        ],
        required=False,
        default='-created_at'
    )
    
    def validate(self, data):
        """Validate search parameters"""
        min_price = data.get('min_price')
        max_price = data.get('max_price')
        
        if min_price and max_price and min_price > max_price:
            raise serializers.ValidationError(_("Minimum price cannot be greater than maximum price"))
        
        return data


class WishlistSerializer(serializers.Serializer):
    """Serializer for wishlist operations"""
    product_id = serializers.UUIDField()
    
    def validate_product_id(self, value):
        """Validate product exists and is active"""
        try:
            product = DigitalProduct.objects.get(id=value, status='ACTIVE')
            return value
        except DigitalProduct.DoesNotExist:
            raise serializers.ValidationError(_("Product not found or inactive"))


class CartItemSerializer(serializers.Serializer):
    """Serializer for cart item operations"""
    product_id = serializers.UUIDField()
    quantity = serializers.IntegerField(min_value=1)
    
    def validate_product_id(self, value):
        """Validate product exists and is active"""
        try:
            product = DigitalProduct.objects.get(id=value, status='ACTIVE')
            return value
        except DigitalProduct.DoesNotExist:
            raise serializers.ValidationError(_("Product not found or inactive"))
    
    def validate(self, data):
        """Validate cart item data"""
        product_id = data.get('product_id')
        quantity = data.get('quantity')
        
        if product_id and quantity:
            try:
                product = DigitalProduct.objects.get(id=product_id)
                
                # Check stock availability
                if not product.unlimited_stock and product.stock_quantity < quantity:
                    raise serializers.ValidationError(
                        _("Only {} items available in stock").format(product.stock_quantity)
                    )
                    
            except DigitalProduct.DoesNotExist:
                pass  # Already handled in validate_product_id
        
        return data