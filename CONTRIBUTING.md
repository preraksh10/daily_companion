# Contributing to Daily Companion

Thanks for helping! This guide covers setup, coding standards and the pull-request process.

## Development setup

1. A Frappe **v16** bench (Python 3.14, Node 24). See the [Frappe docs](https://docs.frappe.io/framework/user/en/installation).
2. Get the app and install it on a development site:
   ```bash
   bench get-app https://github.com/preraksh10/daily_companion --branch develop
   bench --site dev.localhost install-app daily_companion
   bench --site dev.localhost set-config developer_mode 1
   ```
3. Install the git hooks (runs the same checks as CI):
   ```bash
   cd apps/daily_companion
   pip install pre-commit
   pre-commit install
   ```

## Running tests

```bash
bench --site test.localhost set-config allow_tests true
bench --site test.localhost run-tests --app daily_companion
bench --site test.localhost run-tests --app daily_companion --coverage
```

Use a **separate test site** — tests create and delete records.

## Coding standards

**Python**
- Formatting and linting: `ruff` (Frappe config in `pyproject.toml`: tabs, double quotes, line length 110).
- Every `@frappe.whitelist()` function annotates **all** arguments (CI enforces this with `.github/scripts/check_whitelist_annotations.py`).
- State-changing endpoints use `@frappe.whitelist(methods=["POST"])`.
- Read data with `frappe.get_list` / `frappe.qb` and check permissions; never use `ignore_permissions=True` in user-facing code.
- No `frappe.db.commit()` in request code; no raw SQL built from strings.
- Wrap every user-facing string in `_()`; use `.format()` for variables, never f-strings inside `_()`.
- Create DocTypes in the UI with developer mode on and commit the exported JSON — don't hand-edit DocType JSON.
- Schema/data changes after a release ship as idempotent patches in `patches.txt`, with a test.

**JavaScript**
- ESLint + Prettier (via pre-commit). Wrap strings in `__()`. Use `frappe.xcall` for server calls.

**Tests**
- Pure logic: `frappe.tests.UnitTestCase`. Database/API: `frappe.tests.IntegrationTestCase`.
- New features need tests; bug fixes need a regression test. Keep coverage ≥ 80%.

## Commits and pull requests

- Branch from `develop`; open the PR against `develop`.
- Use [Conventional Commits](https://www.conventionalcommits.org/) for commits and the PR title, e.g. `feat(capture): add vCard mapping`, `fix(ics): escape commas`.
- Fill in the PR template checklist. All CI checks must pass before merge.
- Keep PRs focused — one feature or fix per PR.
