# Fintech | Follow the state, not just the screen

Financial messaging documentation needs to distinguish an intended business outcome from transport, processing and audit states. In my Bottomline experience, this included standards such as SWIFT and ISO 20022 and the connectivity lifecycle.

## Questions for a migration guide

| Question | Documentation response |
| --- | --- |
| Which message format is expected? | Define input and output formats and version scope. |
| Where is the transformation performed? | Show boundaries and responsible components. |
| What happens on rejection? | Separate validation failures from delivery problems. |
| What changed? | Provide migration steps, compatibility notes and verification. |

The [Rillframe API lab](../documentation-samples/api-documentation.md) uses fictional event states to demonstrate this kind of clarity without describing real payment rails.
