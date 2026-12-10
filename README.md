# Backup Battery Review

Code review and comparison of UL 9540 battery energy storage for backup power in the Salt Lake City area. It covers two settings:

- **Surgery center backup** (`asc.html`): Utah ASC licensing and CMS/NFPA 99 requirements, battery roles, sizing, and commercial UL 9540 systems.
- **Residential comparison** (`residential.html`): home batteries, cost per kWh, UL 9540 listing basis, and Utah IRC R328 limits.

Live site: https://dmhenke.github.io/BackupBattery/

## Structure

| Path | Contents |
|---|---|
| `reports/*.md` | Source reports (edit these) |
| `build.py` | Converts the reports to HTML (requires [pandoc](https://pandoc.org)) |
| `index.html`, `asc.html`, `residential.html` | Generated pages served by GitHub Pages |

To rebuild after editing a report, run `python3 build.py`, then commit.

These reports are planning-level, not an engineering design or legal opinion.
