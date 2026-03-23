# Jurisdiction Map — Accessibility Legal Requirements

This file provides full legal detail per jurisdiction. The engineering standard is always WCAG 2.2 AA regardless of legal baselines listed here.

**How to use**: Identify the user's applicable jurisdiction(s), determine the legal baseline, then use the WCAG Version Matrix in SKILL.md to classify each issue as `Legal violation`, `Legal gap`, or `Best practice`.

---

## USA — ADA Title II (State & Local Government)

| Field | Detail |
|-------|--------|
| **Law** | Americans with Disabilities Act, Title II |
| **Enforced by** | Department of Justice (DOJ) |
| **Legal baseline** | WCAG 2.1 Level AA |
| **Engineering target** | WCAG 2.2 Level AA |
| **Effective dates** | April 24, 2026 (populations ≥ 50,000) · April 26, 2027 (populations < 50,000) · Special districts: April 24, 2026 |
| **Scope** | Web content and mobile apps of state and local government entities |
| **Exceptions** | Archived web content, preexisting conventional electronic documents, content posted by third parties, linked third-party content, password-protected/intranets (with conditions) |
| **Penalties** | DOJ enforcement; private right of action; compensatory damages; civil penalties |

**Reporting guidance**: Criteria from WCAG 2.1 AA = Legal violation if not met. Criteria only in WCAG 2.2 = Legal gap (fix as best practice; 2.2 is the engineering floor regardless).

---

## USA — ADA Title III (Private Sector / Places of Public Accommodation)

| Field | Detail |
|-------|--------|
| **Law** | Americans with Disabilities Act, Title III |
| **Enforced by** | DOJ + private litigation |
| **Legal baseline** | No federal rule exists. Courts and DOJ guidance reference WCAG 2.0 or 2.1 AA in practice |
| **Engineering target** | WCAG 2.2 Level AA |
| **Effective dates** | No rulemaking finalized as of 2025; litigation ongoing |
| **Scope** | Websites and apps of businesses open to the public (retail, hospitality, financial services, healthcare, etc.) |
| **Risk level** | HIGH — serial litigation; demand letters common; over 4,000 federal web accessibility cases filed annually |
| **Penalties** | Injunctive relief; attorney fees; DOJ civil penalties up to $97,229 (first violation) |

**Reporting guidance**: Use WCAG 2.1 AA as the practical legal baseline for Title III (courts routinely apply it). Flag WCAG 2.2-only items as Legal gap. Always recommend targeting 2.2 AA to future-proof against anticipated rulemaking.

---

## USA — Section 508 (Federal Government)

| Field | Detail |
|-------|--------|
| **Law** | Rehabilitation Act of 1973, Section 508 (as amended) |
| **Enforced by** | Access Board; agency complaint procedures; DOJ |
| **Legal baseline** | WCAG 2.0 Level AA (incorporated by reference into the 2018 Revised 508 Standards) |
| **Engineering target** | WCAG 2.2 Level AA |
| **Effective date** | January 18, 2018 (Revised 508 Standards) |
| **Scope** | Federal agencies' ICT: websites, software, hardware, documents, kiosks, telecom. Also applies to vendors selling ICT to the federal government (through contract requirements). |
| **Key standard** | WCAG 2.0 AA + additional functional performance criteria in 36 CFR Part 1194 |
| **Gaps vs. WCAG 2.2** | Does not require 2.1 or 2.2 criteria (e.g., 1.3.4 Orientation, 1.4.10 Reflow, 2.5.x, 2.4.11–2.4.13, 3.3.7–3.3.8 not legally required) |
| **Penalties** | Agency complaints; federal court; contract termination risk for vendors |

**Reporting guidance**: WCAG 2.0 AA criteria = Legal violation. WCAG 2.1 AA criteria = Legal gap. WCAG 2.2 AA criteria = Legal gap. Always report all gaps against WCAG 2.2 AA; note "Not required under current 508 standards but required under WCAG 2.2 AA engineering target."

---

## EU — European Accessibility Act (EAA) / EN 301 549

| Field | Detail |
|-------|--------|
| **Law** | European Accessibility Act (Directive 2019/882) |
| **Technical standard** | EN 301 549 v3.2.1 (harmonised standard) |
| **Legal baseline** | WCAG 2.1 Level AA (EN 301 549 incorporates WCAG 2.1 by reference) |
| **Engineering target** | WCAG 2.2 Level AA |
| **Effective date** | June 28, 2025 (products and services placed on market after this date) |
| **Transition** | Products/services lawfully provided before June 28, 2025 have a 5-year transition (until 2030) |
| **Scope** | Computers, smartphones, ATMs, payment terminals, e-commerce, banking, e-books, streaming services, transport services — covering private and public sector |
| **Member state transposition** | Each EU member state transposes into national law; enforcement varies by country |
| **Penalties** | Vary by member state; market withdrawal; fines |

**Reporting guidance**: WCAG 2.1 AA criteria = Legal violation (via EN 301 549). WCAG 2.2-only criteria = Legal gap (forward-compatibility). Include EN 301 549 clause references for clients requiring formal compliance documentation (EN 301 549 §9 maps directly to WCAG 2.1).

---

## Canada — AODA (Accessibility for Ontarians with Disabilities Act)

| Field | Detail |
|-------|--------|
| **Law** | AODA — Integrated Accessibility Standards Regulation (IASR), O. Reg. 191/11 |
| **Enforced by** | Accessibility Directorate of Ontario |
| **Legal baseline** | WCAG 2.0 Level AA |
| **Engineering target** | WCAG 2.2 Level AA |
| **Effective dates** | Jan 1, 2021 (large private/non-profit orgs, 50+ employees) · Jan 1, 2021 (public sector already required) |
| **Scope** | Organizations with 1+ employee in Ontario (public and private sector) — applies to websites and web content |
| **Federal parallel** | Accessible Canada Act (ACA, 2019) applies to federally regulated entities; uses EN 301 549 / WCAG 2.1 as reference |
| **Penalties** | Up to $100,000 CAD/day for corporations; $50,000 CAD/day for individuals |

**Reporting guidance**: WCAG 2.0 AA criteria = Legal violation. WCAG 2.1 AA criteria = Legal gap (recommend for ACA compliance and best practice). WCAG 2.2 criteria = Legal gap / best practice.

---

## UK — Equality Act + Public Sector Bodies Accessibility Regulations

| Field | Detail |
|-------|--------|
| **Law** | Equality Act 2010 + The Public Sector Bodies (Websites and Mobile Applications) (No. 2) Accessibility Regulations 2018 |
| **Enforced by** | Equality and Human Rights Commission (EHRC); Cabinet Office (public sector) |
| **Legal baseline** | WCAG 2.1 Level AA (Public Sector Regulations) |
| **Engineering target** | WCAG 2.2 Level AA |
| **Effective dates** | September 23, 2020 (public sector websites) |
| **Scope** | Public sector bodies' websites and apps. Private sector: Equality Act reasonable adjustments duty (no specific WCAG reference in legislation, but WCAG 2.1 used in practice). |
| **Post-Brexit note** | UK did not adopt the EAA. The UK Accessibility Regulations (PSBAR) remain as the primary public sector standard. |

**Reporting guidance**: WCAG 2.1 AA criteria = Legal violation (public sector). WCAG 2.2-only criteria = Legal gap. For private sector, use WCAG 2.1 as the practical expectation under Equality Act reasonable adjustments.

---

## WCAG Version Introduction Reference

Use this to quickly determine which legal baselines cover a given criterion.

| Criterion | Introduced in | ADA Title II | Section 508 | EU EAA | AODA | UK PSBAR |
|-----------|--------------|---|---|---|---|---|
| 1.1.1–1.4.5 (original) | WCAG 2.0 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 1.3.4 Orientation | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 1.3.5 Input Purpose | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 1.4.10 Reflow | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 1.4.11 Non-text Contrast | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 1.4.12 Text Spacing | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 1.4.13 Content on Hover/Focus | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 2.1.4 Character Key Shortcuts | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 2.5.1–2.5.4 | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 4.1.3 Status Messages | WCAG 2.1 | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| 2.4.11 Focus Not Obscured | WCAG 2.2 | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| 2.4.12 Focus Not Obscured (Enhanced) | WCAG 2.2 (AAA) | — | — | — | — | — |
| 2.4.13 Focus Appearance | WCAG 2.2 (AAA) | — | — | — | — | — |
| 2.5.7 Dragging Movements | WCAG 2.2 | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| 2.5.8 Target Size Minimum | WCAG 2.2 | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| 3.2.6 Consistent Help | WCAG 2.2 | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| 3.3.7 Redundant Entry | WCAG 2.2 | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| 3.3.8 Accessible Authentication | WCAG 2.2 | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |

✅ = Legal violation if criterion fails | ⚠️ = Legal gap (not in legal baseline; fix for engineering target) | — = AAA, outside scope

---

## Disclaimer

Jurisdiction mappings reflect the state of law and standards as of mid-2025. Legal requirements change. Always confirm current requirements with qualified legal counsel for compliance-critical decisions. This skill provides engineering guidance, not legal advice.
