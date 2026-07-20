def get_cart(user_id):
    if user_id is None:
        return {"user": None, "items": []}
    return {"user": user_id.upper(), "items": []}


def health():
    return "ok"
