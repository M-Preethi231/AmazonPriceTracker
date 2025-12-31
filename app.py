from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_pymongo import PyMongo
from dotenv import load_dotenv
from datetime import datetime
from scraper import scrape_amazon_product
from mailer import send_price_alert
import os
import sys

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

# Load Mongo URI
mongo_uri = os.getenv("MONGO_URI")
if not mongo_uri:
    print("❌ ERROR: MONGO_URI is not set in your .env file")
    sys.exit(1)

app.config["MONGO_URI"] = mongo_uri
try:
    mongo = PyMongo(app)
    # Test connection
    mongo.cx.server_info()
    print("✅ Connected to MongoDB!")
except Exception as e:
    print("❌ Could not connect to MongoDB:", e)
    sys.exit(1)


@app.route("/")
def welcome():
    return render_template("welcome.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if mongo.db.users.find_one({"email": email}):
            flash("Email already registered", "error")
            return redirect(url_for("register"))

        mongo.db.users.insert_one(
            {"email": email, "password": password, "tracked_products": []}
        )
        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = mongo.db.users.find_one({"email": email})

        if user and user["password"] == password:
            session["email"] = email
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password", "error")
            return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("email", None)
    flash("Logged out successfully", "success")
    return redirect(url_for("login"))


@app.route("/dashboard")
def dashboard():
    if "email" not in session:
        return redirect(url_for("login"))

    user = mongo.db.users.find_one({"email": session["email"]})
    products = user.get("tracked_products", []) if user else []
    return render_template("dashboard.html", products=products)


@app.route("/add_product", methods=["POST"])
def add_product():
    if "email" not in session:
        return redirect(url_for("login"))

    asin = request.form.get("asin")

    if not asin:
        flash("Please enter a valid ASIN", "error")
        return redirect(url_for("dashboard"))

    product_data = scrape_amazon_product(asin)

    if not product_data or not product_data.get("price"):
        flash("Could not fetch product details. Please check the ASIN.", "error")
        return redirect(url_for("dashboard"))

    session["product_data"] = product_data
    return redirect(url_for("set_threshold"))


@app.route("/threshold", methods=["GET", "POST"])
def set_threshold():
    if "email" not in session or "product_data" not in session:
        return redirect(url_for("dashboard"))

    product_data = session["product_data"]

    if request.method == "POST":
        try:
            threshold = float(request.form.get("threshold"))
        except ValueError:
            flash("Please enter a valid threshold amount", "error")
            return redirect(url_for("set_threshold"))

        product_data["threshold"] = threshold
        product_data["last_notified_price"] = float("inf")
        product_data["date_added"] = datetime.now()

        mongo.db.users.update_one(
            {"email": session["email"]},
            {"$push": {"tracked_products": product_data}},
        )

        # Send email immediately if current price <= threshold
        if product_data["price"] <= threshold:
            send_price_alert(
                to_email=session["email"],
                title=product_data["title"],
                url=product_data["url"],
                current_price=product_data["price"],
                threshold=threshold,
            )

        session.pop("product_data", None)
        flash("Product added! You’ll get alerts if the price drops.", "success")
        return redirect(url_for("dashboard"))

    return render_template("threshold.html", product=product_data)


@app.route("/delete_product/<asin>")
def delete_product(asin):
    if "email" not in session:
        return redirect(url_for("login"))

    mongo.db.users.update_one(
        {"email": session["email"]},
        {"$pull": {"tracked_products": {"asin": asin}}},
    )

    flash("Product removed successfully", "success")
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)
