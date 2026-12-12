import sqlite3


SCHEMA = """
CREATE TABLE invoices (
    id INTEGER PRIMARY KEY,
    account_id TEXT NOT NULL,
    description TEXT NOT NULL,
    amount_cents INTEGER NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('paid', 'pending', 'overdue'))
);
"""

INVOICES = [
    (101, "acct_alpha", "Laptop stand", 4500, "paid"),
    (102, "acct_alpha", "Cloud hosting", 12500, "pending"),
    (201, "acct_beta", "Office supplies", 8200, "overdue"),
    (202, "acct_beta", "Design software", 6500, "paid"),
]


def open_database():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO invoices VALUES (?, ?, ?, ?, ?)", INVOICES)
    db.commit()
    return db
