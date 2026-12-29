# Developer quickstart | Submit your first observation

<p class="atlas-label">Original portfolio lab · Rillframe 1.0 · Windows PowerShell</p>

## Prerequisites

- Clone or open the portfolio source repository.
- Use Python 3.10 or newer; no additional dependency is required by the mock.
- Open two terminals in the repository root. Keep the mock on localhost.

## Start the mock

In terminal 1, run:

```powershell
.\.venv\Scripts\python.exe lab/rillframe_mock.py
```

The mock listens at `http://127.0.0.1:8765`.

## Submit and retrieve a synthetic record

In terminal 2:

```powershell
$body = @{ observation_id = "obs_001"; source = "sandbox"; signal = "attention" } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8765/v1/observations" -ContentType "application/json" -Body $body
```

Expected `state`: `review_required`. Retrieve the same record:

```powershell
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8765/v1/observations/obs_001"
```

The returned record matches the original observation. Repeat the POST unchanged to demonstrate duplicate handling. To try a `routine` signal, create another ID such as `obs_002`.

## Troubleshooting

- Connection refused: start the mock in terminal 1 and confirm the port.
- `400 invalid_input`: compare field names and allowed values with the [API reference](api-documentation.md).
- `409 conflict`: retrieve the record and use a new ID for a different observation.

Stop the mock with `Ctrl+C`. All stored data is then discarded. Never use real customer data.
