from flask import Flask, jsonify, request
from http import HTTPStatus

app = Flask(__name__)

# ------------------ General Routes ------------------

@app.route("/", methods=["GET"])
def index():
    return "Welcome to Flask Framework"

@app.route("/cohort-62", methods=["GET"])
def cohort62():
    students_list = ["Michael", "Tyler", "Carlos", "Jonathan", "Ashton", "Robert", "Kirt"]
    return jsonify(students_list)

@app.route("/cohort-100", methods=["GET"])
def cohort100():
    students_list = ["Pam", "Dwight", "Michael", "Oscar"]
    return jsonify(students_list)

@app.route("/contact", methods=["GET"])
def contact():
    info = {"email": "kirtgerman@sdgku.edu", "phone": "123-456-7890"}
    return jsonify(info)

@app.route("/course-information", methods=["GET"])
def course_information():
    info = {
        "title": "Introduction Web API with Flask",
        "duration": "4 sessions",
        "level": "beginner"
    }
    return jsonify(info)

@app.route("/user", methods=["GET"])
def user_information():
    info = {
        "name": "Kirt",
        "role": "Collections Agent",
        "is_active": True,
        "favorite_technologies": ["HTML", "CSS", "JavaScript", "APIs", "DOM"]
    }
    return jsonify(info), HTTPStatus.OK

@app.route("/greet/<string:name>", methods=["GET"])
def greet(name):
    return jsonify({"message": f"Hello {name}"}), HTTPStatus.OK

# ------------ Products -------------
products = [
    {
        "_id": 1,
        "title": "Nintendo Switch",
        "price": 299.99,
        "category": "Entertainment",
        "image": "https://picsum.photos/seed/1/300/300"
    },
    {
        "_id": 2,
        "title": "Smart Refrigerator",
        "price": 999.99,
        "category": "Kitchen",
        "image": "https://picsum.photos/seed/2/300/300"
    },
    {
        "_id": 3,
        "title": "Bluetooth Speaker",
        "price": 79.99,
        "category": "Electronics",
        "image": "https://picsum.photos/seed/3/300/300"
    }
]

# ------------------- COUPONS ---------------
coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10},
    {"_id": 2, "code": "SPOOKY25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50},
    {"_id": 4, "code": "HOLLY40", "discount": 40},
    {"_id": 5, "code": "NewYear26", "discount": 80},
    {"_id": 6, "code": "NewBeer26", "discount": 10},
    {"_id": 7, "code": "BlackLivesMatter", "discount": 100},
    {"_id": 8, "code": "IndiginousLivesMatter", "discount": 100},
    {"_id": 9, "code": "HungarianLivesMatter", "discount": 100},
    {"_id": 10, "code": "Elf4ever", "discount": 100}
]

#-------------------------- Helper ----------------------
def find_coupons(coupon_id):
    return next((c for c in coupons if c["_id"] == coupon_id), None)

# ------------------- ROUTES -------------------

# GET /api/coupons
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return jsonify(coupons), HTTPStatus.OK


# GET /api/coupons/count
@app.route("/api/coupons/count", methods=["GET"])
def get_coupon_count():
    return jsonify({"count": len(coupons)}), HTTPStatus.OK


# POST /api/coupons
@app.route("/api/coupons", methods=["POST"])
def create_coupon():
    data = request.get_json()

    if not data or "code" not in data or "discount" not in data:
        return jsonify({"error": "Invalid coupon data"}), HTTPStatus.BAD_REQUEST

    new_id = max(c["_id"] for c in coupons) + 1
    new_coupon = {
        "_id": new_id,
        "code": data["code"],
        "discount": data["discount"]
    }

    coupons.append(new_coupon)
    return jsonify(new_coupon), HTTPStatus.CREATED


# GET /api/coupons/<int:id>
@app.route("/api/coupons/<int:id>", methods=["GET"])
def get_coupon_by_id(id):
    coupon = find_coupons(id)
    if not coupon:
        return jsonify({"error": f"Coupon with ID {id} not found"}), HTTPStatus.NOT_FOUND

    return jsonify(coupon), HTTPStatus.OK


# PUT /api/coupons/<int:id>
@app.route("/api/coupons/<int:id>", methods=["PUT"])
def update_coupon(id):
    coupon = find_coupons(id)
    if not coupon:
        return jsonify({"error": f"Coupon with ID {id} not found"}), HTTPStatus.NOT_FOUND

    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request body"}), HTTPStatus.BAD_REQUEST

    coupon["code"] = data.get("code", coupon["code"])
    coupon["discount"] = data.get("discount", coupon["discount"])

    return jsonify(coupon), HTTPStatus.OK


# DELETE /api/coupons/<int:id>
@app.route("/api/coupons/<int:id>", methods=["DELETE"])
def delete_coupon(id):
    coupon = find_coupons(id)
    if not coupon:
        return jsonify({"error": f"Coupon with ID {id} not found"}), HTTPStatus.NOT_FOUND

    coupons.remove(coupon)
    return jsonify({"message": "Coupon deleted successfully"}), HTTPStatus.NO_CONTENT


# GET /api/coupons/search?discount=30
@app.route("/api/coupons/search", methods=["GET"])
def search_coupons():
    try:
        max_discount = int(request.args.get("discount", 30))
    except ValueError:
        return jsonify({"error": "Discount must be a number"}), HTTPStatus.BAD_REQUEST

    filtered = [c for c in coupons if c["discount"] < max_discount]
    return jsonify(filtered), HTTPStatus.OK


if __name__ == "__main__":
    app.run(debug=True)
    

# When this file is run directly: __name__ == "__main__"
# When this file is imported as a module: __name__ == "server.py"