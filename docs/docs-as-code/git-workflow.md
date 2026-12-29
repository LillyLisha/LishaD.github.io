# Git workflow | A change should have a trace

The repository is the source of truth for the portfolio. Start from a clean branch, make a scoped change, review it, validate the build, then commit it.

```powershell
git status
git switch -c docs/update-review-guide
# Edit the relevant Markdown and test files in VS Code.
.\.venv\Scripts\python.exe -m mkdocs build --strict
git diff
git add docs/documentation-samples/user-guide.md
git commit -m "docs: clarify review workflow"
```

For a shared repository, open a pull request rather than merging automatically. Its description should record the intent, affected pages, validation performed and unresolved questions. Do not publish private employer files or personal data through Git history.
