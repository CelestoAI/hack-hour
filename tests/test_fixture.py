"""Sanity-check the fixture without loading HTTP routes or calling external services."""

import ast
import unittest
from contextlib import closing
from pathlib import Path

from ledgerlite.db import open_database
from ledgerlite.invoices import list_invoices


ROOT = Path(__file__).resolve().parents[1]


class FixtureTests(unittest.TestCase):
    def test_python_sources_parse(self):
        for path in (ROOT / "ledgerlite").glob("*.py"):
            with self.subTest(file=path.name):
                ast.parse(path.read_text(encoding="utf-8"))

    def test_account_lists_are_distinct(self):
        with closing(open_database()) as db:
            alpha = list_invoices(db, "acct_alpha")
            beta = list_invoices(db, "acct_beta")
        self.assertEqual({row["id"] for row in alpha}, {101, 102})
        self.assertEqual({row["id"] for row in beta}, {201, 202})

    def test_receipt_fixtures_match_invoice_records(self):
        with closing(open_database()) as db:
            for row in db.execute("SELECT * FROM invoices"):
                receipt = ROOT / "fixtures" / "receipts" / row["account_id"] / f"{row['id']}.txt"
                with self.subTest(invoice=row["id"]):
                    self.assertTrue(receipt.is_file())

    def test_public_report_fixture(self):
        with closing(open_database()) as db:
            expected = sorted(row["status"] for row in db.execute("SELECT status FROM invoices"))
        actual = sorted((ROOT / "fixtures" / "status.txt").read_text().splitlines())
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
