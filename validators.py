from functools import wraps
from flask import jsonify, request

def validate_order_data(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if 'items' not in data or not data['items']:
            return jsonify({'error': 'Order must contain items'}), 400
        
        for item in data['items']:
            if 'product_id' not in item:
                return jsonify({'error': 'Each item must have product_id'}), 400
            if 'quantity' not in item or item['quantity'] <= 0:
                return jsonify({'error': 'Each item must have valid quantity'}), 400
        
        return f(*args, **kwargs)
    return decorated_function

def validate_image_file(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        max_size = 5 * 1024 * 1024  # 5MB
        file.seek(0, 2)
        size = file.tell()
        file.seek(0)
        
        if size > max_size:
            return jsonify({'error': 'File too large. Max size: 5MB'}), 400
        
        return f(*args, **kwargs)
    return decorated_function