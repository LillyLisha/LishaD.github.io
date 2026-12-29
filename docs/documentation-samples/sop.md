# Operating procedure | Verify a synthetic observation

<p class="atlas-label">Original portfolio lab · Sample SOP · Version 1.0</p>

**Purpose:** Verify that a Rillframe synthetic observation is retrievable and classified as documented.

**Scope:** Local development or portfolio review only; not real incident response or fraud operations.

**Roles:** The test operator submits synthetic input and records the result. A reviewer checks the record against the expected contract.

## Procedure

1. Confirm that the mock is running on `127.0.0.1:8765`.
2. Choose a new synthetic observation ID and an allowed signal.
3. Submit it using the [quickstart](developer-guide.md).
4. Retrieve the saved record and compare its fields to the original input.
5. Confirm that the signal-to-state mapping matches the [reference](api-documentation.md).
6. Record a pass or mismatch with the synthetic ID and expected/actual state in a local test note.

## Exception handling

If a request fails, record its status and error code, verify the input, and retry only when the input or ID is corrected. Do not infer a real security incident from a lab error.

**Completion criteria:** The record is retrievable, the state matches the contract, and any mismatch is documented for investigation.
