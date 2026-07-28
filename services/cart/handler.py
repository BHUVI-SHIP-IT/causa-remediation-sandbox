def get_cart(user_id):
    if user_id is None:
        return {"user": None, "items": []}
    return {"user": str(user_id).strip().upper(), "items": []}


def health():
    return "ok"
