<div align="center">

# Daily Companion

**Capture from your phone, see your day, and sync Frappe dates to your calendar.**

A free, open-source app for any [Frappe](https://frappe.io) site — works with ERPNext, Frappe CRM, Frappe HR, Helpdesk, India Compliance and more.

[![CI](https://github.com/preraksh10/daily_companion/actions/workflows/ci.yml/badge.svg)](https://github.com/preraksh10/daily_companion/actions/workflows/ci.yml)
[![Linters](https://github.com/preraksh10/daily_companion/actions/workflows/linter.yml/badge.svg)](https://github.com/preraksh10/daily_companion/actions/workflows/linter.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](license.txt)

</div>

> **Status:** early development (Phase 0 — foundation). Features below are planned and land phase by phase; see [CHANGELOG.md](CHANGELOG.md).

## Features (planned)

| Feature | What it does | Works with |
|---|---|---|
| **Quick Capture** | Share a photo, PDF, link or contact from any phone app straight into Frappe (ToDo, Expense Claim, CRM Lead, HD Ticket, or attach to an existing record). Desktop quick-add with `Ctrl+Shift+K`. | Any Frappe site; extra targets when HRMS / ERPNext / CRM / Helpdesk are installed |
| **My Day** | One page (and optional morning email) with your ToDos, pending approvals, unsubmitted drafts, mentions and today's events. | Any Frappe site; extra sections per installed app |
| **Calendar Feed** | A private calendar link (ICS) so Frappe dates appear in Google, Outlook or Apple Calendar. | Any Frappe site |

## Compatibility

| Daily Companion branch | Frappe | Python |
|---|---|---|
| `develop` | v16 | 3.14+ |

Only `frappe` is required. Other apps are detected automatically.

## Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app https://github.com/preraksh10/daily_companion --branch develop
bench --site your-site.local install-app daily_companion
```

Quick Capture's phone sharing requires the site to be served over **HTTPS**.

## Contributing

Contributions are welcome — please read [CONTRIBUTING.md](CONTRIBUTING.md) first. This project follows a [Code of Conduct](CODE_OF_CONDUCT.md).

Report security issues privately as described in [SECURITY.md](SECURITY.md).

## License

[MIT](license.txt)
