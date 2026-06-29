# T-Shirt Sales Website

A simple Python Flask web application for selling t-shirts online.

## Features

- 🛍️ **Product Catalog** - Browse a collection of colorful t-shirts
- 🛒 **Shopping Cart** - Add/remove items from your cart
- 💳 **Checkout** - Complete purchase with shipping and payment info
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile devices
- ✨ **Modern UI** - Clean and intuitive user interface

## Project Structure

```
.
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
└── templates/
    ├── index.html        # Home page with product catalog
    ├── cart.html         # Shopping cart page
    └── checkout.html     # Checkout page
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ablijleven/githubcopilot.git
   cd githubcopilot
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application:**
   ```bash
   python app.py
   ```

2. **Open your browser:**
   ```
   http://localhost:5000
   ```

3. **Browse and shop:**
   - View all available t-shirts on the home page
   - Click "Add to Cart" to select size and quantity
   - Review your cart
   - Proceed to checkout and complete your order

## Available Products

- Classic Blue ($19.99)
- Red Vibes ($21.99)
- Black Essential ($18.99)
- White Clean ($17.99)
- Green Nature ($22.99)

## API Endpoints

- `GET /` - Home page
- `GET /cart` - View shopping cart
- `GET /checkout` - Checkout page
- `POST /api/add-to-cart` - Add item to cart
- `DELETE /api/remove-from-cart/<product_id>/<size>` - Remove item from cart
- `POST /api/process-order` - Process order

## Technologies Used

- **Backend:** Python Flask
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Templating:** Jinja2

## Features to Add

- [ ] User authentication & accounts
- [ ] Product reviews and ratings
- [ ] Search and filtering
- [ ] Real payment processing (Stripe/PayPal)
- [ ] Order history
- [ ] Admin dashboard
- [ ] Database integration
- [ ] Email confirmations
- [ ] Discount codes

## License

MIT License - feel free to use this project for learning and development.

## Author

Created by ablijleven

---

Enjoy shopping! 👕
