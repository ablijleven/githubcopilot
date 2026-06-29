from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Sample t-shirt inventory
shirts = [
    {
        "id": 1,
        "name": "Classic Blue",
        "price": 19.99,
        "color": "Blue",
        "sizes": ["XS", "S", "M", "L", "XL", "XXL"],
        "image": "blue_shirt.jpg",
        "description": "Comfortable classic blue t-shirt"
    },
    {
        "id": 2,
        "name": "Red Vibes",
        "price": 21.99,
        "color": "Red",
        "sizes": ["S", "M", "L", "XL"],
        "image": "red_shirt.jpg",
        "description": "Bold red t-shirt for style"
    },
    {
        "id": 3,
        "name": "Black Essential",
        "price": 18.99,
        "color": "Black",
        "sizes": ["XS", "S", "M", "L", "XL", "XXL"],
        "image": "black_shirt.jpg",
        "description": "Timeless black t-shirt"
    },
    {
        "id": 4,
        "name": "White Clean",
        "price": 17.99,
        "color": "White",
        "sizes": ["M", "L", "XL"],
        "image": "white_shirt.jpg",
        "description": "Pure white t-shirt"
    },
    {
        "id": 5,
        "name": "Green Nature",
        "price": 22.99,
        "color": "Green",
        "sizes": ["S", "M", "L", "XL", "XXL"],
        "image": "green_shirt.jpg",
        "description": "Fresh green t-shirt"
    }
]

cart = []

@app.route('/')
def home():
    """Home page with all t-shirts"""
    return render_template('index.html', shirts=shirts)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    shirt = next((s for s in shirts if s['id'] == product_id), None)
    if shirt:
        return render_template('product.html', shirt=shirt)
    return "Product not found", 404

@app.route('/cart')
def view_cart():
    """View shopping cart"""
    total = sum(item['price'] * item['quantity'] for item in cart)
    return render_template('cart.html', cart=cart, total=total)

@app.route('/api/add-to-cart', methods=['POST'])
def add_to_cart():
    """API endpoint to add item to cart"""
    data = request.json
    product_id = data.get('product_id')
    size = data.get('size')
    quantity = data.get('quantity', 1)
    
    shirt = next((s for s in shirts if s['id'] == product_id), None)
    if not shirt:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    # Check if item already in cart
    cart_item = next((item for item in cart if item['id'] == product_id and item['size'] == size), None)
    
    if cart_item:
        cart_item['quantity'] += quantity
    else:
        cart.append({
            'id': product_id,
            'name': shirt['name'],
            'price': shirt['price'],
            'color': shirt['color'],
            'size': size,
            'quantity': quantity,
            'image': shirt['image']
        })
    
    return jsonify({'success': True, 'message': 'Added to cart', 'cart_count': len(cart)})

@app.route('/api/remove-from-cart/<int:product_id>/<size>', methods=['DELETE'])
def remove_from_cart(product_id, size):
    """API endpoint to remove item from cart"""
    global cart
    cart = [item for item in cart if not (item['id'] == product_id and item['size'] == size)]
    return jsonify({'success': True, 'message': 'Removed from cart'})

@app.route('/checkout')
def checkout():
    """Checkout page"""
    total = sum(item['price'] * item['quantity'] for item in cart)
    return render_template('checkout.html', cart=cart, total=total)

@app.route('/api/process-order', methods=['POST'])
def process_order():
    """API endpoint to process order"""
    data = request.json
    # Here you would typically process payment
    # For now, we'll just simulate successful order
    order_id = f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    return jsonify({
        'success': True,
        'message': 'Order placed successfully',
        'order_id': order_id,
        'total': sum(item['price'] * item['quantity'] for item in cart)
    })

if __name__ == '__main__':
    app.run(debug=True)
