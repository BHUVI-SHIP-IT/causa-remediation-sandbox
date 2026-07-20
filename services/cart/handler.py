def get_cart(user_id):
    # BUG: crashes when user_id is None
    return {"user": user_id.upper(), "items": []}


def health():
    return "ok"
