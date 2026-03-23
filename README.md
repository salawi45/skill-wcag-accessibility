# wcag-accessibility — Claude Skill

A Claude skill for applying and auditing WCAG 2.2 AA accessibility standards during frontend development and testing.

## What it does

This skill gives Claude four operating modes:

**Mode 1 — Component Advisor**
Used during frontend development. Provides semantic HTML guidance, ARIA usage, keyboard behavior specs, focus rules, and WCAG criterion mapping for every component built.

**Mode 2 — Test Runner**
Used in PRs and CI. Runs axe-core scans, keyboard navigation checks, form validation checks, and focus checks. Flags items that require manual review.

**Mode 3 — Issue Reporter**
Formats every finding as a structured issue record containing: WCAG criterion, user impact, affected jurisdictions, legal relevance, fix recommendation, test method, and whether manual review is needed.

**Mode 4 — Jurisdiction Advisor**
Maps technical findings to legal obligations. Covers:

| Jurisdiction | Law | Legal Baseline |
|---|---|---|
| USA | ADA Title II (state/local gov) | WCAG 2.1 AA |
| USA | ADA Title III (private sector) | WCAG 2.0/2.1 AA (litigation standard) |
| USA | Section 508 (federal agencies) | WCAG 2.0 AA |
| EU | EAA / EN 301 549 | WCAG 2.1 AA |
| Canada | AODA (Ontario) | WCAG 2.0 AA |
| UK | Equality Act + PSBAR | WCAG 2.1 AA |

Engineering standard is always **WCAG 2.2 AA** regardless of legal baseline. Legal and technical rules are kept in separate layers.

## Installation

1. Download `wcag-accessibility.skill` from the [latest release](../../releases/latest)
2. In Claude.ai, go to **Settings → Skills**
3. Click **Install skill** and select the downloaded file

## Skill structure
```
wcag-accessibility/
├── SKILL.md                        # Main skill — modes, checklists, report formats
└── references/
    ├── aria-patterns.md            # ARIA patterns for 15+ common widgets
    ├── wcag-checklist.md           # Full WCAG 2.2 AA criterion table
    └── jurisdiction-map.md         # Legal requirements per jurisdiction
```

## Trigger phrases

This skill activates automatically when you:
- Build any UI component, page, or layout
- Ask to audit, test, or review for accessibility
- Mention: `a11y`, `WCAG`, `screen reader`, `keyboard navigation`, `color contrast`, `ARIA`, `focus`, `Section 508`, `ADA`, `AODA`, `EAA`

## Issue record format

Every finding is returned in this format:
```
### Issue: [Title]

| Field               | Value |
|---------------------|-------|
| WCAG Criterion      | X.X.X Name — Level AA — introduced in WCAG 2.x |
| Severity            | Critical / Serious / Moderate / Minor |
| User Impact         | Who is affected and how |
| Jurisdictions       | USA/ADA, EU/EAA, etc. |
| Legal Relevance     | Legal violation / Legal gap / Best practice |
| Test Method         | Automated / Manual-keyboard / Manual-screen reader |
| Manual Review       | Yes / No |

Problem, fix (before/after code), and verification steps.
```

## Versioning

This skill follows [Semantic Versioning](https://semver.org):
- **Major**: Breaking changes to mode structure or output format
- **Minor**: New modes, new jurisdictions, new reference content
- **Patch**: Criterion updates, wording fixes, typo corrections

## Contributing

Issues and pull requests welcome. If a jurisdiction mapping is out of date or a WCAG criterion is missing, please open an issue with a reference to the source.

## License

MIT