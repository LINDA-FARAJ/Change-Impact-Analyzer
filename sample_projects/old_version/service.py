def validate_user(user_id):
    return user_id > 0


def get_user(user_id):
    if validate_user(user_id):
        return {"id": user_id, "name": "Guest", "active": True}
    return None


def calculate_score(points):
    return points * 10


def send_notification(user_id):
    if validate_user(user_id):
        return f"Notification sent to user {user_id}"
    return "Invalid user"


def dashboard(user_id):
    user = get_user(user_id)
    score = calculate_score(5)
    notification = send_notification(user_id)

    return {
        "user": user,
        "score": score,
        "notification": notification
    }