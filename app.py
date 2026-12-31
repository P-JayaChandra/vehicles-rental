import os
from datetime import datetime, date
from decimal import Decimal
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from core.pricing import calculate_price
from core.validators import rental_dates

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-this-secret-key-before-deployment")
DB_URL = os.getenv("DATABASE_URL")
if DB_URL and DB_URL.startswith("mysql://"):
    DB_URL = DB_URL.replace("mysql://", "mysql+pymysql://", 1)
app.config["SQLALCHEMY_DATABASE_URI"] = DB_URL or "mysql+pymysql://root:password@localhost/vehicle_rental"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default="customer", nullable=False)
    bookings = db.relationship("Booking", backref="customer", lazy=True)


class Vehicle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    brand = db.Column(db.String(60), nullable=False)
    category = db.Column(db.String(20), nullable=False)  # Car / Bike
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    fuel = db.Column(db.String(30))
    transmission = db.Column(db.String(30))
    seats = db.Column(db.Integer, default=2)
    daily_rate = db.Column(db.Numeric(10, 2), nullable=False)
    active = db.Column(db.Boolean, default=True, nullable=False)


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_code = db.Column(db.String(20), unique=True, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    vehicle_id = db.Column(db.Integer, db.ForeignKey("vehicle.id"), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    days = db.Column(db.Integer, nullable=False)
    rental_total = db.Column(db.Numeric(10, 2), nullable=False)
    deposit = db.Column(db.Numeric(10, 2), nullable=False)
    total_amount = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), default="Pending", nullable=False)
    payment_status = db.Column(db.String(20), default="Unpaid", nullable=False)
    payment_method = db.Column(db.String(30), default="Simulated card")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    vehicle = db.relationship("Vehicle")


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login", next=request.path))
        return fn(*args, **kwargs)
    return wrapper


def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in as an administrator.", "warning")
            return redirect(url_for("login"))
        if session.get("role") != "admin":
            abort(403)
        return fn(*args, **kwargs)
    return wrapper


@app.context_processor
def inject_today():
    return {"today": date.today().isoformat(), "today_date": date.today()}


@app.route("/")
def index():
    featured = Vehicle.query.filter_by(active=True).order_by(Vehicle.id.desc()).limit(6).all()
    return render_template("index.html", vehicles=featured)


@app.route("/vehicles")
def vehicles():
    category = request.args.get("category", "").strip()
    search = request.args.get("q", "").strip()
    query = Vehicle.query.filter_by(active=True)
    if category in ("Car", "Bike"):
        query = query.filter_by(category=category)
    if search:
        like = f"%{search}%"
        query = query.filter(db.or_(Vehicle.name.ilike(like), Vehicle.brand.ilike(like)))
    items = query.order_by(Vehicle.category, Vehicle.name).all()
    return render_template("vehicles.html", vehicles=items, category=category, search=search)


@app.route("/vehicle/<int:vehicle_id>")
def vehicle_detail(vehicle_id):
    vehicle = Vehicle.query.filter_by(id=vehicle_id, active=True).first_or_404()
    return render_template("vehicle_detail.html", vehicle=vehicle)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter your name, a valid email and a password of at least 6 characters.", "danger")
        elif User.query.filter_by(email=email).first():
            flash("An account with that email already exists.", "danger")
        else:
            user = User(name=name, email=email, phone=phone,
                        password_hash=generate_password_hash(password))
            db.session.add(user)
            db.session.commit()
            session.update(user_id=user.id, user_name=user.name, role=user.role)
            flash("Your account has been created.", "success")
            return redirect(url_for("vehicles"))
    return render_template("auth.html", mode="register")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            session.update(user_id=user.id, user_name=user.name, role=user.role)
            flash(f"Welcome back, {user.name}.", "success")
            destination = request.args.get("next")
            return redirect(destination if destination and destination.startswith("/") else
                            (url_for("admin_dashboard") if user.role == "admin" else url_for("vehicles")))
        flash("Incorrect email or password.", "danger")
    return render_template("auth.html", mode="login")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))


@app.route("/book/<int:vehicle_id>", methods=["GET", "POST"])
@login_required
def book(vehicle_id):
    vehicle = Vehicle.query.filter_by(id=vehicle_id, active=True).first_or_404()
    if request.method == "POST":
        try:
            start, end = rental_dates(request.form.get("start_date", ""), request.form.get("end_date", ""))
        except ValueError as exc:
            flash(str(exc), "danger")
            return render_template("booking.html", vehicle=vehicle)
        conflict = Booking.query.filter(
            Booking.vehicle_id == vehicle.id,
            Booking.status.in_(["Pending", "Confirmed"]),
            Booking.start_date < end,
            Booking.end_date > start
        ).first()
        if conflict:
            flash("This vehicle is already reserved for some of those dates. Please choose another range.", "danger")
            return render_template("booking.html", vehicle=vehicle)
        quote = calculate_price(Decimal(vehicle.daily_rate), start, end, vehicle.category)
        days, rental, deposit = quote.days, quote.base_amount, quote.deposit
        booking = Booking(
            booking_code=f"VR{datetime.utcnow():%y%m%d}{os.urandom(2).hex().upper()}",
            user_id=session["user_id"], vehicle_id=vehicle.id,
            start_date=start, end_date=end, days=days,
            rental_total=rental, deposit=deposit, total_amount=rental + deposit,
            status="Pending", payment_status="Unpaid"
        )
        db.session.add(booking)
        db.session.commit()
        return redirect(url_for("payment", booking_id=booking.id))
    return render_template("booking.html", vehicle=vehicle)


@app.route("/payment/<int:booking_id>", methods=["GET", "POST"])
@login_required
def payment(booking_id):
    booking = Booking.query.filter_by(id=booking_id, user_id=session["user_id"]).first_or_404()
    if request.method == "POST":
        if booking.payment_status == "Paid":
            return redirect(url_for("booking_detail", booking_id=booking.id))
        # Demo-only payment simulation. No card details are stored or transmitted.
        booking.payment_status = "Paid"
        booking.payment_method = "Demo card"
        booking.status = "Confirmed"
        db.session.commit()
        flash("Demo payment successful. Your booking is confirmed.", "success")
        return redirect(url_for("booking_detail", booking_id=booking.id))
    return render_template("payment.html", booking=booking)


@app.route("/my-bookings")
@login_required
def my_bookings():
    items = Booking.query.filter_by(user_id=session["user_id"]).order_by(Booking.created_at.desc()).all()
    return render_template("my_bookings.html", bookings=items)


@app.route("/booking/<int:booking_id>")
@login_required
def booking_detail(booking_id):
    booking = Booking.query.filter_by(id=booking_id, user_id=session["user_id"]).first_or_404()
    return render_template("booking_detail.html", booking=booking)


@app.route("/booking/<int:booking_id>/cancel", methods=["POST"])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.filter_by(id=booking_id, user_id=session["user_id"]).first_or_404()
    if booking.status in ("Pending", "Confirmed") and booking.start_date > date.today():
        booking.status = "Cancelled"
        booking.payment_status = "Refund simulated" if booking.payment_status == "Paid" else "Unpaid"
        db.session.commit()
        flash("Booking cancelled. Any demo refund is recorded as simulated only.", "success")
    else:
        flash("This booking can no longer be cancelled online.", "warning")
    return redirect(url_for("my_bookings"))
