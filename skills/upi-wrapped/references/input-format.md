# Input and privacy

Supported PDF: text-based English Google Pay transaction statement with date, payment direction, name, rupee amount, time and UPI Transaction ID per row. Header totals are checked when detected. Scanned PDFs and other statement layouts are not supported automatically. Failed or refunded entries, if not represented in the expected layout, require manual review; a payment record is not proof of its economic purpose.

CSV (UTF-8):

```csv
date,direction,name,amount
2026-01-02T10:30:00,sent,Demo Merchant,149.50
2026-01-03T14:00:00,received,Demo Contact,250
```

Use local ISO timestamps, `sent`/`received`, display name and positive rupee amount (up to two decimal places). Do not include bank numbers, UPI IDs or phone numbers.

Optional private JSON configuration:

```json
{"aliases":{"demo merchant ltd":"Demo Merchant"},"self_names":["Demo Own Account"],"kinds":{"Demo Merchant":"merchant","Demo Contact":"person"}}
```

Kinds: `person`, `merchant`, `unknown`, `self`. Names are grouped case-insensitively with whitespace normalization, but not fuzzy-matched automatically. All alias labels must be confirmed by the user. The CLI does not persist transaction IDs or account-header identifiers into HTML; contact display names and transfer details remain private.
