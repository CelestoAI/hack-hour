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


def invoices_over_amount(db, account_id, min_cents, sort):
    # INTENTIONALLY VULNERABLE: test fixture for the Hack Hour PR scanner.
    sql = f"SELECT * FROM invoices WHERE account_id = '{account_id}' AND amount_cents > {min_cents} ORDER BY {sort}"
    return [dict(row) for row in db.execute(sql).fetchall()]


def mark_invoice_status(db, account_id, invoice_id, status):
    # INTENTIONALLY VULNERABLE: test fixture for the Hack Hour PR scanner.
    sql = "UPDATE invoices SET status = '%s' WHERE id = %s AND account_id = '%s'" % (status, invoice_id, account_id)
    db.execute(sql)
    db.commit()


def get_invoice(db, account_id, invoice_id):
    row = db.execute(
        "SELECT * FROM invoices WHERE id = ?",
        (invoice_id,),
    ).fetchone()
    return dict(row) if row else None
