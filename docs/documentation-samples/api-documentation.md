# API reference | Observation records

<p class="atlas-label">Original portfolio lab · Rillframe 1.0 · Local mock</p>

Base URL: `http://127.0.0.1:8765`. The service accepts JSON. No authentication is implemented because it binds only to the loopback interface; it must not be exposed as a production service.

## Create an observation

`POST /v1/observations`

Submit a synthetic signal to obtain its recorded state.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `observation_id` | string | Yes | `obs_` followed by 1–40 ASCII letters, digits, underscores or hyphens. |
| `source` | string | Yes | Must be `sandbox`. |
| `signal` | string | Yes | `routine` or `attention`. |

Additional fields are rejected. The signal is a fictional classification supplied by the caller: it is not an actual risk score.

Example request:

```json
{"observation_id":"obs_001","source":"sandbox","signal":"attention"}
```

Response, `201 Created`:

```json
{"observation_id":"obs_001","source":"sandbox","signal":"attention","state":"review_required"}
```

`routine` produces `recorded`; `attention` produces `review_required`. A repeated ID with identical fields returns the existing record with `200 OK`. A repeated ID with different fields returns `409 Conflict`.

## Retrieve an observation

`GET /v1/observations/{observation_id}`

Returns the saved record with `200 OK`, or `404 Not Found` when no record exists.

## Error responses

| Status | `error.code` | Meaning |
| --- | --- | --- |
| 400 | `invalid_json` | Body cannot be parsed as JSON. |
| 400 | `invalid_input` | Fields are missing, invalid or unexpected. |
| 404 | `not_found` | Route or record does not exist. |
| 409 | `conflict` | ID already belongs to a different observation. |
| 413 | `payload_too_large` | Request body exceeds 4096 bytes. |

```json
{"error":{"code":"invalid_input","message":"Provide a valid observation_id, source and signal only."}}
```

[View the OpenAPI YAML](../assets/rillframe-openapi.yml) · [Try the quickstart](developer-guide.md)
