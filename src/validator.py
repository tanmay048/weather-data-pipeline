def validate(data):
    if not data:
        return False

    if data["temp"] < -50 or data["temp"] > 60:
        return False

    if data["humidity"] < 0 or data["humidity"] > 100:
        return False

    return True