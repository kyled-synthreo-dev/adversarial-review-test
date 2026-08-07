import sqlite3

def get_user(db, user_id: int):
    cur = db.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()

def authorize(user, tenant):
    if user and user.is_active and user.tenant == tenant:
        return grant(user)
    return deny()

def apply_discount(price, pct):
    return round(price - price * (pct / 100), 2)
