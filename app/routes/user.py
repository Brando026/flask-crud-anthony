from flask import Blueprint, request, jsonify, abort
from app.database import get_db_connection

user_bp = Blueprint('user', __name__, url_prefix='/users')


# GET /users
@user_bp.route("", methods=["GET"])
def get_all_users():
    db = get_db_connection()

    users = db.execute(
        "SELECT * FROM users"
    ).fetchall()

    user_list = []

    for user in users:
        user_list.append({
            "id": user["id"],
            "username": user["username"],
            "email": user["email"],
            "password": user["password"]
        })

    return jsonify(user_list), 200


# GET /users/<id>
@user_bp.route("/<int:user_id>", methods=["GET"])
def get_single_user(user_id):

    db = get_db_connection()

    user = db.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    if user is None:
        return jsonify({
            "error": "Usuario no encontrado"
        }), 404

    return jsonify({
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
        "password": user["password"]
    }), 200


# POST /users
@user_bp.route("", methods=["POST"])
def create_user():

    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    db = get_db_connection()

    cursor = db.execute(
        """
        INSERT INTO users (username, email, password)
        VALUES (?, ?, ?)
        """,
        (username, email, password)
    )

    db.commit()

    return jsonify({
        "message": "Usuario creado correctamente",
        "id": cursor.lastrowid
    }), 201


# PUT /users/<id>
@user_bp.route("/<int:user_id>", methods=["PUT"])
def update_user(user_id):

    db = get_db_connection()

    user = db.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    if user is None:
        return jsonify({
            "error": "Usuario no encontrado"
        }), 404

    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    db.execute(
        """
        UPDATE users
        SET username = ?, email = ?, password = ?
        WHERE id = ?
        """,
        (username, email, password, user_id)
    )

    db.commit()

    return jsonify({
        "message": "Usuario actualizado correctamente"
    }), 200


# DELETE /users/<id>
@user_bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):

    db = get_db_connection()

    user = db.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    if user is None:
        return jsonify({
            "error": "Usuario no encontrado"
        }), 404

    db.execute(
        "DELETE FROM users WHERE id = ?",
        (user_id,)
    )

    db.commit()

    return jsonify({
        "message": "Usuario eliminado correctamente"
    }), 200