"""
Hotels Models

TODO:
- [ ] Import necessary Django modules
- [ ] Create Hotel model
  - [ ] Fields: owner (FK to User), name, description, address
  - [ ] Fields: city, country, location_lat, location_lng
  - [ ] Fields: rating_avg, total_reviews, is_active
  - [ ] Fields: check_in_time, check_out_time
  - [ ] Fields: amenities (JSONField), images (JSONField), policies (JSONField)
  - [ ] Add Meta class (ordering, indexes)
  - [ ] Add __str__ method
  - [ ] Add custom methods (calculate_rating, etc.)
- [ ] Create RoomType model
  - [ ] Fields: hotel (FK), name, description, capacity
  - [ ] Fields: base_price, images, amenities
  - [ ] Fields: is_available, quantity
  - [ ] Add Meta class
  - [ ] Add __str__ method
- [ ] Create Availability model
  - [ ] Fields: room_type (FK), date, available_rooms, price
  - [ ] Add unique_together constraint
- [ ] Create HotelAmenity model
  - [ ] Fields: name, icon, category
- [ ] Create Review model
  - [ ] Fields: hotel (FK), user (FK), rating, comment
  - [ ] Fields: created_at, is_verified
  - [ ] Add Meta class (ordering)
"""
