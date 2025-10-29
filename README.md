<<<<<<< HEAD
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
=======
# Gemcart Backend

A Flask-based REST API for a jewelry e-commerce platform.

## Features

- User authentication (JWT)
- Product management
- Category management
- Order processing
- Review system

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create environment file:
```bash
cp .env.example .env
```

3. Run the application:
```bash
python run.py
```

## API Endpoints

### Authentication
- POST `/api/auth/register` - Register user
- POST `/api/auth/login` - Login user
- GET `/api/auth/profile` - Get user profile

### Products
- GET `/api/products` - List products
- POST `/api/products` - Create product (sellers only)
- GET `/api/products/<id>` - Get product details

### Categories
- GET `/api/categories` - List categories

## Database

SQLite database will be created automatically on first run.

[Render] https://gemcart-backend.onrender.com
>>>>>>> 1d67dc3b832b8ca81cca5f663802bf89335c9101
