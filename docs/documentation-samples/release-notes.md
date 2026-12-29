# Release notes | Rillframe 1.0

<p class="atlas-label">Original portfolio lab · Initial reference implementation</p>

## What's available

- Create synthetic observations with a strict three-field request contract.
- Retrieve an observation using its ID while the mock process is running.
- Distinguish routine observations from review-required observations using an explicit state.
- Return the existing record for identical duplicate submissions and a conflict for different content using the same ID.

## Known limitations

- Localhost only, with no authentication, persistence or actual risk engine.
- No observation updates, review resolution, deletion, dashboard or webhook.
- Restarting the mock discards all observations.

## Verification

Run the [quickstart](developer-guide.md) and the unit tests. Review the [API contract](api-documentation.md) before changing integrations. This is a demonstration release, not a production software release.
