from flask import Flask, request, jsonify
from database import users
from bson.objectid import ObjectId

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to User Records API"


# Create User
@app.route("/users", methods=["POST"])
def add_user():

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "No data provided"
        }), 400

    required_fields = ["name", "email", "age"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "message": f"{field} is required"
            }), 400

    result = users.insert_one(data)

    return jsonify({
        "message": "User added successfully",
        "id": str(result.inserted_id)
    }), 201


# Get All Users
@app.route("/users", methods=["GET"])
def get_users():

    all_users = []

    for user in users.find():
        all_users.append({
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"],
            "age": user["age"]
        })

    return jsonify(all_users)


# Get Single User
@app.route("/users/<id>", methods=["GET"])
def get_user(id):

    try:
        user = users.find_one({"_id": ObjectId(id)})

        if user:
            return jsonify({
                "id": str(user["_id"]),
                "name": user["name"],
                "email": user["email"],
                "age": user["age"]
            })

        return jsonify({
            "message": "User not found"
        }), 404

    except:
        return jsonify({
            "message": "Invalid User ID"
        }), 400


# Update User
@app.route("/users/<id>", methods=["PUT"])
def update_user(id):

    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "message": "No data provided"
            }), 400

        result = users.update_one(
            {"_id": ObjectId(id)},
            {"$set": data}
        )

        if result.modified_count > 0:
            return jsonify({
                "message": "User updated successfully"
            })

        return jsonify({
            "message": "User not found or no changes made"
        }), 404

    except:
        return jsonify({
            "message": "Invalid User ID"
        }), 400


# Delete User
@app.route("/users/<id>", methods=["DELETE"])
def delete_user(id):

    try:
        result = users.delete_one({"_id": ObjectId(id)})

        if result.deleted_count > 0:
            return jsonify({
                "message": "User deleted successfully"
            })

        return jsonify({
            "message": "User not found"
        }), 404

    except:
        return jsonify({
            "message": "Invalid User ID"
        }), 400


if __name__ == "__main__":
    app.run(debug=True)