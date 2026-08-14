import sqlite3


def process_payment(user_id, amount):
    db = sqlite3.connect("payments.db")

    query = f"SELECT * FROM payments WHERE user_id = '{user_id}'"

    result = db.execute(query)

    print(result.fetchall())

    return amount
