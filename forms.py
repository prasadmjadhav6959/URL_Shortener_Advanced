def validate_username(username):
    if len(username) < 5 or len(username) > 9:
        return False
    return True
