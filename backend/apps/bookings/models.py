"""
Bookings Models

TODO:
- [ ] Import necessary Django modules
- [ ] Create Booking model
  - [ ] Fields: user (FK), hotel (FK), room_type (FK)
  - [ ] Fields: booking_number (unique), check_in_date, check_out_date
  - [ ] Fields: num_guests, num_rooms, total_amount, commission_amount
  - [ ] Fields: status (PENDING, CONFIRMED, CANCELLED, COMPLETED)
  - [ ] Fields: payment_status (PENDING, PAID, REFUNDED)
  - [ ] Fields: special_requests (TextField)
  - [ ] Add Meta class (ordering, indexes)
  - [ ] Add __str__ method
  - [ ] Add custom methods (calculate_nights, calculate_total, etc.)
- [ ] Create BookingGuest model
  - [ ] Fields: booking (FK), first_name, last_name, email, phone
- [ ] Add signals for booking confirmation
"""
