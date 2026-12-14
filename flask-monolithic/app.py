from datetime import datetime
from functools import wraps
from flask import Flask, jsonify, render_template, request, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-demo-secret-before-deployment"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///foodexpress.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

class Restaurant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    cuisine = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(300), default="")
    is_active = db.Column(db.Boolean, default=True)

class MenuItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(300), default="")
    category = db.Column(db.String(80), default="Main")
    price = db.Column(db.Float, nullable=False)
    is_available = db.Column(db.Boolean, default=True)

class CartItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey("menu_item.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    total = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(40), default="PLACED")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    item_name = db.Column(db.String(120), nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)

class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    method = db.Column(db.String(40), default="DEMO")
    status = db.Column(db.String(40), default="PENDING")
    transaction_ref = db.Column(db.String(80), unique=True)

class Delivery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    partner_name = db.Column(db.String(100), default="FoodExpress Delivery")
    status = db.Column(db.String(40), default="PREPARING")
    address = db.Column(db.String(300), default="")

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            return jsonify({"error": "Please log in first"}), 401
        return fn(*args, **kwargs)
    return wrapper

def user_payload(user):
    return {"id": user.id, "name": user.name, "email": user.email}

def seed_data():
    if Restaurant.query.count() == 0:
        r = Restaurant(name="FoodExpress Kitchen", cuisine="Multi-cuisine",
                       description="Fresh meals prepared with care.")
        db.session.add(r)
        db.session.flush()
        db.session.add_all([
            MenuItem(restaurant_id=r.id, name="Classic Burger", description="Grilled patty, lettuce and house sauce.", category="Burgers", price=149),
            MenuItem(restaurant_id=r.id, name="Paneer Wrap", description="Spiced paneer with fresh vegetables.", category="Wraps", price=129),
            MenuItem(restaurant_id=r.id, name="Margherita Pizza", description="Tomato, mozzarella and basil.", category="Pizza", price=219),
            MenuItem(restaurant_id=r.id, name="Masala Fries", description="Crispy fries with house seasoning.", category="Sides", price=89),
            MenuItem(restaurant_id=r.id, name="Cold Coffee", description="Chilled creamy coffee.", category="Drinks", price=99)
        ])
        db.session.commit()

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "architecture": "monolithic", "backend": "Flask",
                    "modules": ["users", "restaurants", "menu", "cart", "orders", "payments", "tracking", "delivery"]})

@app.post("/api/register")
def register():
    data = request.get_json() or {}
    name, email, password = data.get("name", "").strip(), data.get("email", "").strip().lower(), data.get("password", "")
    if not name or not email or len(password) < 6:
        return jsonify({"error": "Enter a name, valid email and password (at least 6 characters)."}), 400
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "An account with this email already exists."}), 409
    user = User(name=name, email=email, password_hash=generate_password_hash(password))
    db.session.add(user); db.session.commit()
    session["user_id"] = user.id
    return jsonify({"message": "Account created", "user": user_payload(user)}), 201

@app.post("/api/login")
def login():
    data = request.get_json() or {}
    user = User.query.filter_by(email=data.get("email", "").strip().lower()).first()
    if not user or not check_password_hash(user.password_hash, data.get("password", "")):
        return jsonify({"error": "Incorrect email or password."}), 401
    session["user_id"] = user.id
    return jsonify({"message": "Login successful", "user": user_payload(user)})

@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify({"message": "Logged out"})

@app.get("/api/me")
def me():
    user = db.session.get(User, session.get("user_id")) if session.get("user_id") else None
    return jsonify({"user": user_payload(user) if user else None})

@app.get("/api/restaurants")
def restaurants():
    return jsonify([{"id": r.id, "name": r.name, "cuisine": r.cuisine, "description": r.description}
                    for r in Restaurant.query.filter_by(is_active=True).all()])

@app.post("/api/restaurants")
def add_restaurant():
    data = request.get_json() or {}
    if not data.get("name") or not data.get("cuisine"):
        return jsonify({"error": "Restaurant name and cuisine are required."}), 400
    r = Restaurant(name=data["name"], cuisine=data["cuisine"], description=data.get("description", ""))
    db.session.add(r); db.session.commit()
    return jsonify({"id": r.id, "name": r.name, "cuisine": r.cuisine}), 201

@app.get("/api/menu")
def menu():
    rows = db.session.query(MenuItem, Restaurant.name).join(Restaurant).filter(
        MenuItem.is_available.is_(True), Restaurant.is_active.is_(True)).all()
    return jsonify([{"id": m.id, "restaurant_id": m.restaurant_id, "restaurant": rn,
                     "name": m.name, "description": m.description, "category": m.category, "price": m.price}
                    for m, rn in rows])

@app.post("/api/menu")
def add_menu_item():
    data = request.get_json() or {}
    if not data.get("name") or not data.get("restaurant_id") or float(data.get("price", 0)) <= 0:
        return jsonify({"error": "Name, restaurant and a positive price are required."}), 400
    item = MenuItem(restaurant_id=data["restaurant_id"], name=data["name"],
                    description=data.get("description", ""), category=data.get("category", "Main"),
                    price=float(data["price"]))
    db.session.add(item); db.session.commit()
    return jsonify({"id": item.id, "name": item.name}), 201

@app.get("/api/cart")
@login_required
def get_cart():
    rows = db.session.query(CartItem, MenuItem).join(MenuItem).filter(CartItem.user_id == session["user_id"]).all()
    items = [{"id": c.id, "menu_item_id": m.id, "name": m.name, "price": m.price,
              "quantity": c.quantity, "subtotal": round(m.price*c.quantity, 2)} for c, m in rows]
    return jsonify({"items": items, "total": round(sum(x["subtotal"] for x in items), 2)})

@app.post("/api/cart")
@login_required
def add_to_cart():
    data = request.get_json() or {}
    item = db.session.get(MenuItem, data.get("menu_item_id"))
    quantity = int(data.get("quantity", 1))
    if not item or not item.is_available or quantity < 1:
        return jsonify({"error": "Choose an available item and valid quantity."}), 400
    row = CartItem.query.filter_by(user_id=session["user_id"], menu_item_id=item.id).first()
    if row: row.quantity += quantity
    else: db.session.add(CartItem(user_id=session["user_id"], menu_item_id=item.id, quantity=quantity))
    db.session.commit()
    return get_cart()

@app.patch("/api/cart/<int:cart_item_id>")
@login_required
def update_cart(cart_item_id):
    row = CartItem.query.filter_by(id=cart_item_id, user_id=session["user_id"]).first_or_404()
    quantity = int((request.get_json() or {}).get("quantity", 1))
    if quantity <= 0: db.session.delete(row)
    else: row.quantity = quantity
    db.session.commit()
    return get_cart()

@app.delete("/api/cart/<int:cart_item_id>")
@login_required
def remove_cart_item(cart_item_id):
    row = CartItem.query.filter_by(id=cart_item_id, user_id=session["user_id"]).first_or_404()
    db.session.delete(row); db.session.commit()
    return get_cart()

@app.post("/api/checkout")
@login_required
def checkout():
    rows = db.session.query(CartItem, MenuItem).join(MenuItem).filter(CartItem.user_id == session["user_id"]).all()
    if not rows: return jsonify({"error": "Your cart is empty."}), 400
    total = round(sum(m.price*c.quantity for c, m in rows), 2)
    order = Order(user_id=session["user_id"], total=total, status="PLACED")
    db.session.add(order); db.session.flush()
    for cart_item, menu_item in rows:
        db.session.add(OrderItem(order_id=order.id, item_name=menu_item.name,
                                 unit_price=menu_item.price, quantity=cart_item.quantity))
        db.session.delete(cart_item)
    payment = Payment(order_id=order.id, amount=total, method="DEMO",
                      status="SUCCESS", transaction_ref=f"DEMO-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{order.id}")
    delivery = Delivery(order_id=order.id, address=(request.get_json() or {}).get("address", "Customer pickup / demo address"))
    db.session.add_all([payment, delivery]); db.session.commit()
    return jsonify({"message": "Order placed. Simulated payment successful.", "order_id": order.id,
                    "total": total, "payment_status": payment.status}), 201

@app.get("/api/orders")
@login_required
def orders():
    result = []
    for o in Order.query.filter_by(user_id=session["user_id"]).order_by(Order.created_at.desc()).all():
        items = OrderItem.query.filter_by(order_id=o.id).all()
        payment = Payment.query.filter_by(order_id=o.id).first()
        delivery = Delivery.query.filter_by(order_id=o.id).first()
        result.append({"id": o.id, "total": o.total, "status": o.status,
                       "created_at": o.created_at.strftime("%d %b %Y, %I:%M %p"),
                       "items": [{"name": i.item_name, "quantity": i.quantity, "price": i.unit_price} for i in items],
                       "payment_status": payment.status if payment else "PENDING",
                       "delivery_status": delivery.status if delivery else "NOT_ASSIGNED"})
    return jsonify(result)

@app.patch("/api/orders/<int:order_id>/status")
def update_order_status(order_id):
    data = request.get_json() or {}
    allowed = {"PLACED", "CONFIRMED", "PREPARING", "OUT_FOR_DELIVERY", "DELIVERED", "CANCELLED"}
    order = db.session.get(Order, order_id)
    if not order: return jsonify({"error": "Order not found."}), 404
    if data.get("status") not in allowed: return jsonify({"error": "Invalid order status."}), 400
    order.status = data["status"]
    delivery = Delivery.query.filter_by(order_id=order.id).first()
    if delivery: delivery.status = data["status"]
    db.session.commit()
    return jsonify({"message": "Order and delivery status updated.", "status": order.status})

@app.get("/api/deliveries")
@login_required
def deliveries():
    rows = db.session.query(Delivery, Order).join(Order).filter(Order.user_id == session["user_id"]).all()
    return jsonify([{"id": d.id, "order_id": o.id, "partner": d.partner_name,
                     "status": d.status, "address": d.address} for d, o in rows])

with app.app_context():
    db.create_all()
    seed_data()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
