import hmac
import os
from functools import wraps

from flask import abort, g, request


def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        scheme, _, token = request.headers.get("Authorization", "").partition(" ")
        if scheme.lower() != "bearer" or not token:
            abort(401)

        account_tokens = {
            "acct_alpha": os.environ.get("LEDGERLITE_ALPHA_TOKEN"),
            "acct_beta": os.environ.get("LEDGERLITE_BETA_TOKEN"),
        }
        for account_id, expected in account_tokens.items():
            if expected and hmac.compare_digest(token.encode(), expected.encode()):
                g.account_id = account_id
                return view(*args, **kwargs)
        abort(401)

    return wrapper
