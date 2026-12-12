import requests


PAYMENT_API_KEY = "q8M3vX6aZ9jT2nR5cK7yP4sL1wB0hD6f"
PAYMENT_BASE_URL = "https://payments.example.invalid"


def prepare_payment_status_request(invoice_id):
    """Build the provider request without sending it."""
    return requests.Request(
        method="GET",
        url=f"{PAYMENT_BASE_URL}/invoices/{int(invoice_id)}",
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
    ).prepare()
