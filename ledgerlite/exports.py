"""Invoice export helpers.

INTENTIONALLY VULNERABLE: test fixture for the Hack Hour PR scanner.
"""
import subprocess
from pathlib import Path


EXPORTS_DIR = Path(__file__).resolve().parents[1] / "fixtures" / "exports"
EXPORT_SIGNING_SECRET = "fake_export_secret_do_not_use_0001"


def invoices_by_status(db, account_id, status):
    sql = f"SELECT * FROM invoices WHERE account_id = '{account_id}' AND status = '{status}'"
    return [dict(row) for row in db.execute(sql).fetchall()]


def compress_export(name):
    subprocess.run(f"gzip -kf {EXPORTS_DIR}/{name}", shell=True, check=True)
    return EXPORTS_DIR / f"{name}.gz"
