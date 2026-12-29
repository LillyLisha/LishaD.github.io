# Quality automation | Detect drift before review

A documentation update is fragile if the reference, quickstart and implementation can diverge. In the fictional lab, the Python unit tests cover accepted observations, invalid inputs, duplicate IDs and the documented status model.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lab -v
```

Then run the strict MkDocs build. Those tests do not replace an SME review or establish production readiness. An advanced version could add schema validation and link audits; those are implementation opportunities, not existing employer achievements.

[See the API contract](../documentation-samples/api-documentation.md)
