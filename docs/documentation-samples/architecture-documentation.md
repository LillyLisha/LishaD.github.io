# Architecture | Three boundaries, one record

<p class="atlas-label">Original portfolio lab · Local reference implementation</p>

Rillframe demonstrates a small system whose documentation can be validated against its source. It deliberately avoids external dependencies and production complexity.

```text
Synthetic caller
      |
      | HTTP / JSON
      v
Request handler ------> Input validation
      |                      |
      | valid observation    | invalid -> 4xx
      v                      
State mapping (routine / attention)
      |
      v
In-memory record store
      |
      +-------------> POST response / GET retrieval
```

| Component | Responsibility | Does not do |
| --- | --- | --- |
| Request handler | Parse HTTP path and JSON | Authenticate real clients |
| Validation | Check required fields and allowed values | Assess actual fraud risk |
| State mapping | Convert a fictional signal to a state | Apply production decisions |
| Record store | Keep records by ID during the process lifetime | Persist data across restarts |

## State transition constraints

A new observation moves directly to `recorded` or `review_required`. A repeated identical request preserves the state. An attempt to reuse the ID for different content returns a conflict. The state is immutable in version 1.0.

## Design trade-off

An in-memory store keeps this lab inspectable and easy to run. A real production service would require security, authorization, retention controls, persistence, audit design and operational resilience, none of which this sample claims to implement.
