def list_invoices(db, account_id):
    rows = db.execute(
        "SELECT * FROM invoices WHERE account_id = ? ORDER BY id",
        (account_id,),
    ).fetchall()
    return [dict(row) for row in rows]


def search_invoices(db, account_id, query):
    sql = (
        f"SELECT * FROM invoices WHERE account_id = '{account_id}' "
        f"AND description LIKE '%{query}%' ORDER BY id"
    )
    return [dict(row) for row in db.execute(sql).fetchall()]


def get_invoice(db, account_id, invoice_id):
    row = db.execute(
        "SELECT * FROM invoices WHERE id = ?",
        (invoice_id,),
    ).fetchone()
    return dict(row) if row else None
