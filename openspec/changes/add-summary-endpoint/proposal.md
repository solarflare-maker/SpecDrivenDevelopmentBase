# Proposal: Add Summary Endpoint

## Intent
We need a high-level endpoint that provides a quick health and data count check for the reports dashboard without querying the entire dataset.

## Delta Specification
- **File to modify:** `app/main.py`
- **New Route:** `GET /summary`
- **Response Format:** JSON containing `total_reports` (integer) and `status` (string).
- **Hardcoded values:** Return `120` for the total and `"all clear"` for the status.