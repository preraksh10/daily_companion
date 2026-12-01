## What does this PR do?

<!-- Short description. Link the issue: "Closes #123". -->

## How was it tested?

<!-- Tests added/updated, manual steps, screenshots for UI changes. -->

## Checklist

- [ ] PR title follows Conventional Commits (`feat:`, `fix:`, `docs:` …)
- [ ] Tests added or updated; `bench run-tests --app daily_companion` passes locally
- [ ] Whitelisted methods are fully type-annotated; state-changing ones are POST-only
- [ ] No `ignore_permissions=True` / `frappe.db.commit()` in user-facing code (or justified in a comment)
- [ ] User-facing strings wrapped in `_()` / `__()`
- [ ] DocType JSON exported via developer mode (not hand-edited)
- [ ] Patch added for schema/data changes (if any)
- [ ] Docs / CHANGELOG updated
- [ ] Screenshots included for UI changes
