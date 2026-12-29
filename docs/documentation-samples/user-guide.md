# User workflow | Interpret the observation

<p class="atlas-label">Original portfolio lab · Operations reader</p>

Rillframe is a local API-only simulation, not an operations dashboard. A reviewer receives an observation record through the retrieval endpoint and interprets the state shown.

## What each state means

| State | Meaning in the lab | Next action |
| --- | --- | --- |
| `recorded` | The caller supplied a routine synthetic signal. | Confirm the record exists; no review task is simulated. |
| `review_required` | The caller supplied an attention synthetic signal. | Inspect the returned record and record a test note outside the mock. |

## Verify a record

1. Ask for its observation ID.
2. Retrieve it using the [developer quickstart](developer-guide.md).
3. Compare the ID and signal with the synthetic test input.
4. Check the state against the table above.

The mock does not let a reviewer resolve, approve or decline observations. Those proposed actions are outside this version. It provides no real risk decision. For a missing record, repeat the request using the correct ID and confirm the mock has not restarted.
