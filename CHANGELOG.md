# Changelog

All notable changes to this skill are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Versioning follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] — 2026-03-22

### Added
- **Mode 1 — Component Advisor**: semantic HTML checklist, ARIA guidance, keyboard behavior specs, WCAG criterion mapping per build step
- **Mode 2 — Test Runner**: axe-core scan templates (jest-axe + Playwright), keyboard navigation checks, form validation checks, focus checks, manual review flags, CI pipeline recommendations
- **Mode 3 — Issue Reporter**: structured issue record format with WCAG criterion, severity, user impact, jurisdiction, legal relevance, test method, and manual review flag
- **Mode 4 — Jurisdiction Advisor**: legal baseline mapping for USA/ADA Title II, USA/ADA Title III, USA/Section 508, EU/EAA, Canada/AODA, UK/PSBAR
- `references/wcag-checklist.md`: full WCAG 2.2 AA criterion table organized by principle
- `references/aria-patterns.md`: implementation patterns for 15+ common widgets (modal, tabs, accordion, combobox, menu, tooltip, alert, form errors, skip link, icon buttons)
- `references/jurisdiction-map.md`: full legal detail per jurisdiction including effective dates, sector scope, penalties, and criterion-version coverage matrix