# Image Uploads, Orders, and Checkers

My contribution to the GemCart backend project.

## Features Implemented

### 1. Orders Management
- Create orders with multiple items
- Get user orders
- Order validation
- Total calculation

### 2. Image Upload
- Upload product images
- File type validation (png, jpg, jpeg, gif, webp)
- File size validation (max 5MB)
- Secure filename handling

### 3. Validators/Checkers
- Order data validation
- Image file validation
- Error handling

## Files
- `routes/orders.py` - Order management endpoints
- `routes/image_upload.py` - Image upload endpoint
- `validators.py` - Validation decorators