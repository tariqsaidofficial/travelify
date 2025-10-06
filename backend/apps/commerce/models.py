"""
Commerce Models - Digital products and e-commerce system
"""
import uuid
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from django.contrib.auth import get_user_model

User = get_user_model()


class ProductCategory(models.Model):
    """
    Digital product categories with hierarchical structure
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Category information
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True)
    
    # Hierarchical structure
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children',
        help_text=_("Parent category")
    )
    
    # Display settings
    icon = models.CharField(max_length=50, blank=True)
    image = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    
    # SEO fields
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(max_length=300, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'product_categories'
        verbose_name = _('Product Category')
        verbose_name_plural = _('Product Categories')
        ordering = ['sort_order', 'name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        """Auto-generate slug if not provided"""
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_full_path(self):
        """Get full category path"""
        if self.parent:
            return f"{self.parent.get_full_path()} > {self.name}"
        return self.name
    
    def get_children(self):
        """Get all child categories"""
        return self.children.filter(is_active=True)
    
    def get_products_count(self):
        """Get count of products in this category"""
        return self.products.filter(is_active=True).count()


class DigitalProduct(models.Model):
    """
    Digital products for sale
    """
    class Status(models.TextChoices):
        DRAFT = 'DRAFT', _('Draft')
        PENDING = 'PENDING', _('Pending Approval')
        ACTIVE = 'ACTIVE', _('Active')
        INACTIVE = 'INACTIVE', _('Inactive')
        SUSPENDED = 'SUSPENDED', _('Suspended')
    
    class ProductType(models.TextChoices):
        DIGITAL_SERVICE = 'DIGITAL_SERVICE', _('Digital Service')
        SOFTWARE = 'SOFTWARE', _('Software')
        EBOOK = 'EBOOK', _('E-book')
        COURSE = 'COURSE', _('Online Course')
        TEMPLATE = 'TEMPLATE', _('Template')
        MEDIA = 'MEDIA', _('Media File')
        OTHER = 'OTHER', _('Other')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Seller information
    seller = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='products',
        help_text=_("Product seller")
    )
    
    # Product information
    name = models.CharField(max_length=200, help_text=_("Product name"))
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(help_text=_("Product description"))
    short_description = models.TextField(
        max_length=300,
        blank=True,
        help_text=_("Short product description")
    )
    
    # Category and type
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.CASCADE,
        related_name='products',
        help_text=_("Product category")
    )
    
    product_type = models.CharField(
        max_length=20,
        choices=ProductType.choices,
        default=ProductType.DIGITAL_SERVICE,
        help_text=_("Type of digital product")
    )
    
    # Pricing
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text=_("Product price")
    )
    
    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
        help_text=_("Discounted price")
    )
    
    # Inventory
    stock_quantity = models.PositiveIntegerField(
        default=0,
        help_text=_("Available stock quantity")
    )
    
    unlimited_stock = models.BooleanField(
        default=True,
        help_text=_("Product has unlimited stock")
    )
    
    # Media and files
    images = models.JSONField(
        default=list,
        blank=True,
        help_text=_("Product images URLs")
    )
    
    download_files = models.JSONField(
        default=list,
        blank=True,
        help_text=_("Downloadable files URLs")
    )
    
    preview_url = models.URLField(
        blank=True,
        help_text=_("Product preview URL")
    )
    
    # Status and visibility
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        help_text=_("Product status")
    )
    
    is_featured = models.BooleanField(
        default=False,
        help_text=_("Featured product")
    )
    
    # Statistics
    downloads_count = models.PositiveIntegerField(
        default=0,
        help_text=_("Total downloads count")
    )
    
    views_count = models.PositiveIntegerField(
        default=0,
        help_text=_("Total views count")
    )
    
    rating_avg = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0.00,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        help_text=_("Average rating")
    )
    
    total_reviews = models.PositiveIntegerField(
        default=0,
        help_text=_("Total number of reviews")
    )
    
    # SEO fields
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(max_length=300, blank=True)
    tags = models.JSONField(default=list, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'digital_products'
        verbose_name = _('Digital Product')
        verbose_name_plural = _('Digital Products')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['seller']),
            models.Index(fields=['category']),
            models.Index(fields=['status']),
            models.Index(fields=['price']),
            models.Index(fields=['rating_avg']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        """Auto-generate slug if not provided"""
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def is_active(self):
        """Check if product is active"""
        return self.status == self.Status.ACTIVE
    
    def get_effective_price(self):
        """Get the effective selling price"""
        if self.discount_price and self.discount_price < self.price:
            return self.discount_price
        return self.price
    
    def get_discount_percentage(self):
        """Calculate discount percentage"""
        if self.discount_price and self.discount_price < self.price:
            return int(((self.price - self.discount_price) / self.price) * 100)
        return 0
    
    def is_in_stock(self):
        """Check if product is in stock"""
        return self.unlimited_stock or self.stock_quantity > 0
    
    def increment_downloads(self):
        """Increment download count"""
        self.downloads_count += 1
        self.save(update_fields=['downloads_count'])
    
    def increment_views(self):
        """Increment view count"""
        self.views_count += 1
        self.save(update_fields=['views_count'])


class Order(models.Model):
    """
    Customer orders for digital products
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', _('Pending')
        CONFIRMED = 'CONFIRMED', _('Confirmed')
        PROCESSING = 'PROCESSING', _('Processing')
        COMPLETED = 'COMPLETED', _('Completed')
        CANCELLED = 'CANCELLED', _('Cancelled')
        REFUNDED = 'REFUNDED', _('Refunded')
    
    class PaymentStatus(models.TextChoices):
        PENDING = 'PENDING', _('Pending')
        PAID = 'PAID', _('Paid')
        FAILED = 'FAILED', _('Failed')
        REFUNDED = 'REFUNDED', _('Refunded')
    
    # Primary key
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Customer information
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='orders',
        help_text=_("Customer who placed the order")
    )
    
    # Order identification
    order_number = models.CharField(
        max_length=20,
        unique=True,
        help_text=_("Unique order number")
    )
    
    # Pricing
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Order subtotal")
    )
    
    tax_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Tax amount")
    )
    
    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text=_("Discount amount")
    )
    
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Total order amount")
    )
    
    # Status tracking
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text=_("Order status")
    )
    
    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
        help_text=_("Payment status")
    )
    
    # Additional information
    notes = models.TextField(
        blank=True,
        help_text=_("Order notes")
    )
    
    # Loyalty points
    loyalty_points_earned = models.PositiveIntegerField(
        default=0,
        help_text=_("Loyalty points earned from this order")
    )
    
    loyalty_points_used = models.PositiveIntegerField(
        default=0,
        help_text=_("Loyalty points used for this order")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'orders'
        verbose_name = _('Order')
        verbose_name_plural = _('Orders')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['order_number']),
            models.Index(fields=['status']),
            models.Index(fields=['payment_status']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Order {self.order_number} - {self.user.get_full_name()}"
    
    def save(self, *args, **kwargs):
        """Generate order number if not provided"""
        if not self.order_number:
            self.order_number = self.generate_order_number()
        super().save(*args, **kwargs)
    
    @staticmethod
    def generate_order_number():
        """Generate unique order number"""
        import random
        import string
        from datetime import datetime
        
        prefix = "ORD"
        timestamp = datetime.now().strftime("%Y%m%d")
        random_suffix = ''.join(random.choices(string.digits, k=4))
        return f"{prefix}{timestamp}{random_suffix}"
    
    def calculate_total(self):
        """Calculate order total"""
        return self.subtotal + self.tax_amount - self.discount_amount
    
    def get_items_count(self):
        """Get total number of items in order"""
        return self.items.aggregate(
            total=models.Sum('quantity')
        )['total'] or 0


class OrderItem(models.Model):
    """
    Individual items within an order
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Relationships
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        help_text=_("Order this item belongs to")
    )
    
    product = models.ForeignKey(
        DigitalProduct,
        on_delete=models.CASCADE,
        related_name='order_items',
        help_text=_("Product being ordered")
    )
    
    # Item details
    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        help_text=_("Quantity ordered")
    )
    
    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Price per unit at time of order")
    )
    
    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text=_("Total price for this item")
    )
    
    # Product snapshot (in case product details change)
    product_name = models.CharField(max_length=200)
    product_description = models.TextField(blank=True)
    
    # Download tracking
    download_count = models.PositiveIntegerField(
        default=0,
        help_text=_("Number of times downloaded")
    )
    
    download_limit = models.PositiveIntegerField(
        default=5,
        help_text=_("Maximum number of downloads allowed")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'order_items'
        verbose_name = _('Order Item')
        verbose_name_plural = _('Order Items')
        unique_together = ['order', 'product']
    
    def __str__(self):
        return f"{self.product_name} x{self.quantity} - {self.order.order_number}"
    
    def save(self, *args, **kwargs):
        """Calculate total price and save product snapshot"""
        self.total_price = self.unit_price * self.quantity
        self.product_name = self.product.name
        self.product_description = self.product.short_description
        super().save(*args, **kwargs)
    
    def can_download(self):
        """Check if item can be downloaded"""
        return (self.order.payment_status == Order.PaymentStatus.PAID and 
                self.download_count < self.download_limit)
    
    def record_download(self):
        """Record a download"""
        if self.can_download():
            self.download_count += 1
            self.save(update_fields=['download_count'])
            self.product.increment_downloads()
            return True
        return False


class ProductReview(models.Model):
    """
    Product reviews and ratings
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Relationships
    product = models.ForeignKey(
        DigitalProduct,
        on_delete=models.CASCADE,
        related_name='reviews',
        help_text=_("Product being reviewed")
    )
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='product_reviews',
        help_text=_("User who wrote the review")
    )
    
    # Review content
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text=_("Rating from 1 to 5 stars")
    )
    
    title = models.CharField(
        max_length=200,
        blank=True,
        help_text=_("Review title")
    )
    
    comment = models.TextField(
        help_text=_("Review comment")
    )
    
    # Status
    is_verified = models.BooleanField(
        default=False,
        help_text=_("Review has been verified")
    )
    
    is_featured = models.BooleanField(
        default=False,
        help_text=_("Featured review")
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'product_reviews'
        verbose_name = _('Product Review')
        verbose_name_plural = _('Product Reviews')
        ordering = ['-created_at']
        unique_together = ['product', 'user']  # One review per user per product
        indexes = [
            models.Index(fields=['product', 'is_verified']),
            models.Index(fields=['rating']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.product.name} ({self.rating}★)"
