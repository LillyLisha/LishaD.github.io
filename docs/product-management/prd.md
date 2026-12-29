# Requirements note | Rillframe 1.0

**Problem hypothesis:** A developer testing an observation workflow needs a predictable contract for recording and retrieving a synthetic signal, including duplicate-request behavior.

**Target users:** A developer integrating a local test client; a reviewer inspecting a synthetic record.

## Goals and scope

| Requirement | Acceptance signal |
| --- | --- |
| Submit one synthetic observation | Valid input returns a record and `201`. |
| Retrieve by ID | Existing ID returns its record and `200`. |
| Classify the signal | Routine maps to recorded; attention maps to review required. |
| Handle duplicates | Identical repeat returns `200`; changed repeat returns `409`. |
| Report invalid inputs | Invalid request returns a clear error code. |

Out of scope: production authentication, persistence, real risk scoring, dashboard, review resolution and regulatory compliance claims.

## Success criteria

For this demonstration, success means the documented examples and tests agree with the implementation. No adoption, revenue or customer satisfaction metric is claimed because the lab has no real users.
