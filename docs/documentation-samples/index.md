# Open Lab | Rillframe

**Rillframe** is an original fictional observation service designed for this portfolio. It receives a synthetic observation and records whether it requires human review. It is not a payment processor, a fraud engine or any employer's product. Its rules are deliberately simple so the documentation and implementation can be independently inspected.

## Follow one event across six deliverables

| Start with | What you'll examine |
| --- | --- |
| [Developer quickstart](developer-guide.md) | Run a local mock and submit an observation |
| [API reference](api-documentation.md) | Request schema, states, response codes, examples |
| [User workflow](user-guide.md) | Interpret a recorded observation or review request |
| [Architecture](architecture-documentation.md) | Interface boundaries and lifecycle |
| [Operating procedure](sop.md) | A controlled verification workflow |
| [Release notes](release-notes.md) | How changes are explained to users |

The same scenario continues in [product design](../product-management/index.md). The source repository contains the runnable, local-only Python mock and tests. The [OpenAPI contract](../assets/rillframe-openapi.yml) is supplied as a source artifact.

!!! note "Scope"
    All examples are synthetic. Do not submit real transactions, credentials, sensitive records or personal information to the mock. Data is kept in memory and disappears when the server stops.
