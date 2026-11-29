def validate_user(user_id):
    return user_id > 0


def get_user(user_id):
    if validate_user(user_id):
        return {"id": user_id, "name": "Guest"}
    return None


def calculate_score(points):
    return points * 10


def old_report():
    return "Legacy report"


def dashboard(user_id):
    user = get_user(user_id)
    score = calculate_score(5)
    return {"user": user, "score": score}