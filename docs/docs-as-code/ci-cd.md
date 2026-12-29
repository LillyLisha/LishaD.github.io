# Build and release | Validate before publishing

My proposed publishing workflow separates local authoring from external deployment.

| Gate | Check | Evidence |
| --- | --- | --- |
| Source | Scoped diff, clear intent | Git status and review |
| Build | Navigation and content parse correctly | `mkdocs build --strict` |
| Contract | Fictional lab behavior agrees with examples | `python -m unittest discover -s lab -v` |
| UX | Read on narrow and wide screens, verify theme toggle | Manual review |
| Privacy | No confidential or personal data | Publication review |

GitHub Actions and GitHub Pages are planned deployment mechanisms; this refresh does not configure or execute publishing. The repository owner can approve those later.
