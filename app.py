from flask import Flask, request, jsonify

app = Flask(__name__)

def make_response(status: str, data=None, message: str | None = None, http_status: int = 200):
    body = {
        "status": status,
        "data": data,
        "message": message
    }
    return jsonify(body), http_status


# ----------------------------------
# 미들웨어: 요청 로그 출력
# ----------------------------------
@app.before_request
def log_request():
    print(f"[REQUEST] {request.method} {request.path} from {request.remote_addr}")


users = {}
current_id = 1


# ----------------------------------
# 1) POST API 2개
# ----------------------------------

# POST /users : 사용자 생성 (정상 201, 잘못된 요청 400)
@app.route("/users", methods=["POST"])
def create_user():
    global current_id
    body = request.get_json()

    if not body or "name" not in body:
        return make_response(
            status="fail",
            message="Field 'name' is required.",
            http_status=400
        )

    users[current_id] = body["name"]
    created = {"id": current_id, "name": users[current_id]}
    current_id += 1

    return make_response(
        status="success",
        data=created,
        message="User created.",
        http_status=201
    )


# POST /login : 로그인 시도 (성공 200, 유저 없음 404)
@app.route("/login", methods=["POST"])
def login():
    body = request.get_json()

    if not body or "user_id" not in body:
        return make_response(
            status="fail",
            message="Field 'user_id' is required.",
            http_status=400
        )

    user_id = body["user_id"]

    if user_id not in users:
        return make_response(
            status="fail",
            message="User not found.",
            http_status=404
        )

    return make_response(
        status="success",
        data={"user_id": user_id, "name": users[user_id]},
        message=f"Welcome, {users[user_id]}!",
        http_status=200
    )


# ----------------------------------
# 2) GET API 2개
# ----------------------------------

# GET /users : 전체 유저 목록 조회 (항상 200)
@app.route("/users", methods=["GET"])
def get_users():
    return make_response(
        status="success",
        data=users,
        message="All users.",
        http_status=200
    )


# GET /users/<id> : 단일 유저 조회 (200 or 404)
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    if user_id not in users:
        return make_response(
            status="fail",
            message="User not found.",
            http_status=404
        )

    return make_response(
        status="success",
        data={"id": user_id, "name": users[user_id]},
        message="User found.",
        http_status=200
    )


# ----------------------------------
# 3) PUT API 2개
# ----------------------------------

# PUT /users/<id> : 유저 이름 수정 (200, 400, 404)
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return make_response(
            status="fail",
            message="User not found.",
            http_status=404
        )

    body = request.get_json()
    if not body or "name" not in body:
        return make_response(
            status="fail",
            message="Field 'name' is required.",
            http_status=400
        )

    users[user_id] = body["name"]

    return make_response(
        status="success",
        data={"id": user_id, "name": users[user_id]},
        message="User updated.",
        http_status=200
    )


# PUT /maintenance : 서버 점검 상태
@app.route("/maintenance", methods=["PUT"])
def maintenance_mode():
    return make_response(
        status="error",
        message="Server under maintenance.",
        http_status=503
    )


# ----------------------------------
# 4) DELETE API 2개
# ----------------------------------

# DELETE /users/<id> : 유저 삭제 (200 or 404)
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return make_response(
            status="fail",
            message="User not found.",
            http_status=404
        )

    deleted_name = users[user_id]
    del users[user_id]

    return make_response(
        status="success",
        data={"id": user_id, "name": deleted_name},
        message="User deleted.",
        http_status=200
    )


# DELETE /crash-test : 서버 오류 테스트용
@app.route("/crash-test", methods=["DELETE"])
def crash_test():
    return make_response(
        status="error",
        message="Simulated internal server error.",
        http_status=500
    )


if __name__ == "__main__":
    app.run(debug=True)
