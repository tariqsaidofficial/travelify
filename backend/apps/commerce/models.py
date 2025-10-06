"""
Commerce Models

TODO:
- [ ] Create DigitalProduct model
  - [ ] Fields: seller (FK), name, description, price
  - [ ] Fields: category (FK), images, is_active
  - [ ] Fields: stock_quantity, downloads_count
- [ ] Create ProductCategory model
  - [ ] Fields: name, slug, description, parent (self FK)
- [ ] Create Order model
  - [ ] Fields: user (FK), products (M2M), total_amount
  - [ ] Fields: status, payment_status
- [ ] Create OrderItem model
  - [ ] Fields: order (FK), product (FK), quantity, price
"""
