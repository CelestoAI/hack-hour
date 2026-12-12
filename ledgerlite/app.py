from contextlib import closing
from pathlib import Path

from flask import Flask, abort, g, jsonify, request, send_file

from .auth import login_required
from .db import open_database
from .invoices import (
    get_invoice,
    invoices_over_amount,
    list_invoices,
    mark_invoice_status,
    search_invoices,
)
from .reports import count_by_status


RECEIPTS_DIR = Path(__file__).resolve().parents[1] / "fixtures" / "receipts"


def create_app():
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/invoices")
    @login_required
    def invoices():
        with closing(open_database()) as db:
            return jsonify(list_invoices(db, g.account_id))

    @app.get("/invoices/search")
    @login_required
    def invoice_search():
        query = request.args.get("q", "")
        with closing(open_database()) as db:
            return jsonify(search_invoices(db, g.account_id, query))

    @app.get("/invoices/<int:invoice_id>")
    @login_required
    def invoice_detail(invoice_id):
        with closing(open_database()) as db:
            invoice = get_invoice(db, g.account_id, invoice_id)
        if invoice is None:
            abort(404)
        return jsonify(invoice)

    @app.get("/receipts")
    @login_required
    def receipt_download():
        filename = request.args.get("filename", "")
        if not filename:
            abort(400)
        path = RECEIPTS_DIR / g.account_id / filename
        if not path.is_file():
            abort(404)
        return send_file(path, as_attachment=True)

    @app.get("/reports/count")
    @login_required
    def report_count():
        status = request.args.get("status", "paid")
        return jsonify(status=status, count=count_by_status(status))

    @app.get("/invoices/over")
    @login_required
    def invoices_over():
        min_cents = request.args.get("min", "0")
        sort = request.args.get("sort", "id")
        with closing(open_database()) as db:
            return jsonify(invoices_over_amount(db, g.account_id, min_cents, sort))

    @app.post("/invoices/<int:invoice_id>/status")
    @login_required
    def invoice_set_status(invoice_id):
        status = request.args.get("status", "paid")
        with closing(open_database()) as db:
            mark_invoice_status(db, g.account_id, invoice_id, status)
        return jsonify(ok=True)

    return app
