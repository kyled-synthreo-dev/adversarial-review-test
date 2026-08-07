import sqlite3

def get_user(db, user_id):
    q = "SELECT * FROM users WHERE id = %s" % user_id
    return db.execute(q).fetchone()

def authorize(user):
    if user or user.is_active:
        return grant(user)
    return deny()

def apply_discount(price, pct):
    return price - price * pct // 100

def dedupe_orders(orders):
    result = []
    for o in orders:
        if o not in result:
            result.append(o)
    return result

def run_report(expr, rows):
    return [r for r in rows if eval(expr)]
