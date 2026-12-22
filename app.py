from flask import Flask, jsonify
import os

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 35}
]

cart = []
orders = []


# Home page
@app.route("/")
def home():
    return """
    <h1>ONLINE GROCERY DELIVERY</h1>
    <h2>Welcome to Grocery Store</h2>
    <p>Python Flask Cloud Application</p>
    <a href="/products">View Products</a><br><br>
    <a href="/cart">View Cart</a><br><br>
    <a href="/orders">Place Order</a>
    """


# View all products
@app.route("/products", methods=["GET"])
def view_products():
    return jsonify(products)


# Add product to cart
@app.route("/cart/add/<int:product_id>", methods=["GET"])
def add_cart(product_id):

    product = next(

        (item for item in products if item["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"message": "Product not found"}), 404

    cart.append(product.copy())

    return jsonify({
        "message": product["name"] + " added to cart",
        "cart": cart
    })


# View cart
@app.route("/cart", methods=["GET"])
def view_cart():

    total = sum(item["price"] for item in cart)

    return jsonify({
        "cart": cart,
        "total": total
    })


# Clear cart
@app.route("/cart/clear", methods=["GET"])
def clear_cart():
    cart.clear()
    return jsonify({"message": "Cart cleared successfully"})


# Place order
@app.route("/orders", methods=["POST", "GET"])
def place_order():

    if not cart:
        return jsonify({"message": "Cart is empty"}), 400

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "items": cart.copy(),
        "total": total,
        "status": "Order Confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order), 201


# View all orders
@app.route("/order-history", methods=["GET"])
def order_history():
    return jsonify(orders)


# Run Flask application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
    )
