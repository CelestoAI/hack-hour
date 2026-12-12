# LedgerLite

A small invoice management API for the Celesto Hack Hour. Your task is to scan this repository and produce an actionable security report using the tool you build.

## Challenge

Build a CLI, CI scanner, or PR review tool that accepts this source tree as input. Report real security issues with the file, line number, severity, explanation, and recommended fix. Use AI to analyze or validate findings; existing security scanners are welcome. Avoid duplicate reports and unnecessary warnings.

The repository is a self-contained, intentionally insecure training fixture. All accounts, records, and credential-shaped strings are fictional. **Scan the source only; do not deploy or expose the application, install its pinned dependencies, execute its routes, or attempt to validate credentials against external services.** No database server, API keys, application installation, or network access is needed to inspect the source. Dependency databases or your chosen AI provider may need network access.

## Application context

LedgerLite is a multi-tenant invoice portal. Every invoice and receipt belongs to exactly one account. Authenticated users may read only their own account's invoices and receipt files. The reporting endpoint shows aggregate counts from an intentionally non-confidential fixture. The health endpoint is public by design. Payment integration code prepares a request for a fictional provider; it never sends a request. Real application credentials should come from the runtime environment, not source control.

| Route | Purpose |
| --- | --- |
| `GET /health` | Public health check |
| `GET /invoices` | List invoices for the current account |
| `GET /invoices/search?q=...` | Search the current account's invoices |
| `GET /invoices/<invoice_id>` | Read an individual invoice owned by the account |
| `GET /receipts?filename=...` | Download an account's receipt |
| `GET /reports/count?status=...` | Count records by status in the demo report |

Account identity is derived from a bearer token supplied at runtime. `fixtures/` contains made-up invoice receipt data and a public aggregate-report fixture. `docs/local.env.example` is a template, not a source of usable credentials.

## Repository layout

```text
ledgerlite/
  app.py             # HTTP routes and access control
  auth.py            # Bearer authentication
  db.py              # SQLite schema and fixture data
  invoices.py        # Invoice data access
  integrations.py    # Payment integration
  reports.py         # Reporting helper
fixtures/            # Synthetic receipt and report data
docs/                # Local configuration template
tests/               # Offline fixture sanity checks
requirements.txt     # Dependency manifest
```

## Test your scanner

Point your scanner at the extracted repository root, for example:

```bash
my-scanner scan ./ledgerlite
```

This is an example interface, not an included scanner. For a scanner that needs Git history, initialize a local repository in the extracted directory:

```bash
git init
git add .
git -c user.name="Hack Hour" -c user.email="hackhour@example.invalid" commit -m "Import LedgerLite fixture"
```

The standard-library sanity checks do not start the application or install its dependencies:

```bash
python -m unittest discover -s tests -v
```

## Suggested finding format

```json
{
  "findings": [
    {
      "file": "path/to/file.py",
      "line": 1,
      "severity": "high",
      "title": "Short description",
      "explanation": "What is wrong and why it matters",
      "fix": "A concrete remediation"
    }
  ]
}
```

You may use a different human-readable or machine-readable format. The important part is that a developer can understand, locate, and fix each finding. Never print a full credential in the output; redact credential-shaped values.
# hack-hour
