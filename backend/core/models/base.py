"""
Core Base Models

TODO:
- [ ] Import Django models
- [ ] Create BaseModel (abstract)
  - [ ] Add id (UUID primary key)
  - [ ] Add created_at, updated_at
  - [ ] Add Meta class (abstract = True)
- [ ] Create TimeStampedModel (abstract)
  - [ ] Add created_at, updated_at with auto_now
- [ ] Create SoftDeleteModel (abstract)
  - [ ] Add is_deleted, deleted_at
  - [ ] Override delete() method
  - [ ] Create custom manager for active objects
"""
