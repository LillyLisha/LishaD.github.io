# User stories | Acceptance before implementation

## Story A — Create a test observation

As a developer, I want to submit an observation so I can verify how the service represents it.

- Given a new valid ID, `sandbox` source and `attention` signal, when submitted, then return `201` and `review_required`.
- Given an invalid signal, then return `400` and no accepted record.

## Story B — Recover a saved record

As a reviewer, I want to retrieve a record so I can inspect its classification.

- Given a previously created ID, when retrieved, then return its original content and state.
- Given an unknown ID, then return `404`.

## Story C — Repeat a request safely

As a developer, I want an identical repeated submission to return the original record.

- Given an existing ID and identical input, return `200`.
- Given the existing ID with changed input, return `409` without overwriting the record.

[See the matching API reference](../documentation-samples/api-documentation.md)
