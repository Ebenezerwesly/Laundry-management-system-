from flask import Flask, jsonify, request, abort
import json

from .models import db, Customer, Order

app = Flask(__name__)

# Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///laundry.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# Helper serialization functions
def order_to_dict(order):
    return order.to_dict()

def customer_to_dict(customer):
    return customer.to_dict()

# ------------------- Orders API -------------------
@app.route('/orders', methods=['GET'])
def list_orders():
    orders = Order.query.all()
    return jsonify([order_to_dict(o) for o in orders])

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json() or {}
    if "customer_id" not in data:
        abort(400, "customer_id required")
    items_json = json.dumps(data.get('items', []))
    order = Order(customer_id=data['customer_id'], items=items_json, status=data.get('status', 'Received'))
    db.session.add(order)
    db.session.commit()
    return jsonify(order_to_dict(order)), 201

@app.route('/orders/<int:oid>', methods=['PUT'])
def update_order(oid):
    order = Order.query.get_or_404(oid)
    data = request.get_json() or {}
    if 'customer_id' in data:
        order.customer_id = data['customer_id']
    if 'items' in data:
        order.items = json.dumps(data['items'])
    if 'status' in data:
        order.status = data['status']
    db.session.commit()
    return jsonify(order_to_dict(order))

@app.route('/orders/<int:oid>', methods=['DELETE'])
def delete_order(oid):
    order = Order.query.get_or_404(oid)
    db.session.delete(order)
    db.session.commit()
    return '', 204

# ------------------- Customers API -------------------
@app.route('/customers', methods=['GET'])
def list_customers():
    customers = Customer.query.all()
    return jsonify([customer_to_dict(c) for c in customers])

@app.route('/customers', methods=['POST'])
def create_customer():
    data = request.get_json() or {}
    customer = Customer(name=data.get('name', ''), phone=data.get('phone', ''), email=data.get('email', ''))
    db.session.add(customer)
    db.session.commit()
    return jsonify(customer_to_dict(customer)), 201

@app.route('/customers/<int:cid>', methods=['PUT'])
def update_customer(cid):
    customer = Customer.query.get_or_404(cid)
    data = request.get_json() or {}
    if 'name' in data:
        customer.name = data['name']
    if 'phone' in data:
        customer.phone = data['phone']
    if 'email' in data:
        customer.email = data['email']
    db.session.commit()
    return jsonify(customer_to_dict(customer))

@app.route('/customers/<int:cid>', methods=['DELETE'])
def delete_customer(cid):
    customer = Customer.query.get_or_404(cid)
    db.session.delete(customer)
    db.session.commit()
    return '', 204

# Serve the static frontend (index.html) from the src/frontend folder
@app.route('/')
def serve_frontend():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.static_folder = '../frontend'
    app.run(debug=True)
