from flask_sqlalchemy import SQLAlchemy

# Initialize the SQLAlchemy object; it will be attached to the Flask app in app.py
db = SQLAlchemy()

class Customer(db.Model):
    __tablename__ = "customers"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(40))
    email = db.Column(db.String(120))

    def to_dict(self):
        return {"id": self.id, "name": self.name, "phone": self.phone, "email": self.email}

class Order(db.Model):
    __tablename__ = "orders"
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customers.id"), nullable=False)
    items = db.Column(db.Text)  # JSON‑encoded list of item strings
    status = db.Column(db.String(30), default="Received")
    customer = db.relationship("Customer", backref="orders")

    def to_dict(self):
        import json
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "items": json.loads(self.items) if self.items else [],
            "status": self.status,
        }
