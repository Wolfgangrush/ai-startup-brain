# startup-india-employment-drafting

> **Open-source Claude-compatible plugin for drafting employment documents for Indian startups.**
>
> Six-agent drafting pipeline · Employment contracts · Offer letters with salary structure · POSH Policy · Internal Committee · DPDP Act 2023 employee data overlay · 4-state Shops & Establishments compliance.
>
> Released under MIT. Open infrastructure for the Indian startup community.

---

## Table of contents

1. [What this plugin does](#what-this-plugin-does)
2. [Case-type skills](#case-type-skills)
3. [Statutory overlays](#statutory-overlays)
4. [POSH compliance](#posh-compliance)
5. [DPDP Act 2023 overlay](#dpdp-act-2023-overlay)
6. [Salary structure](#salary-structure)
7. [Sibling plugins](#sibling-plugins)
8. [Disclaimer](#disclaimer)
9. [License](#license)

---

## What this plugin does

This plugin generates employment documents for Indian startups — the legal infrastructure for hiring, compensating, and managing employees in compliance with Indian labour law, tax law, and workplace safety law. It covers:

- **Employment Contracts** — for startups with 1-100 employees (Shops & Establishments Act + Standing Orders for >100)
- **Offer Letters** — with compliant salary structure (Basic, HRA, Conveyance, Special Allowance, perquisite tax)
- **POSH Policy** — mandatory Sexual Harassment policy with Internal Committee constitution and Annual Report stub
- **HR Policy Manual** — leave, attendance, code of conduct, IT usage, data protection

---

## Case-type skills

### 1. `employment-standard` — Employment Contract (Standard)

**Statutory authority:** Shops and Establishments Act (state-specific: MH/KA/DL/TN) · Industrial Employment (Standing Orders) Act 1946 · Payment of Wages Act 1936 · Minimum Wages Act 1948 · Indian Contract Act 1872.

**Use case:** A startup hiring its first employees needs compliant employment contracts with notice periods, confidentiality, IP assignment, and non-compete clauses.

**Output:** Employment Contract (.docx) · Confidentiality + IP Assignment Annexure · Standing Orders stub (if >100 employees) · Stamp Duty Cover Note (4-state).

### 2. `employment-offer` — Offer Letter + Salary Structure

**Statutory authority:** Income Tax Act 1961 (Basic/HRA/Allowance structure) · EPF & MP Act 1952 · ESI Act 1948 · Payment of Gratuity Act 1972 · Payment of Bonus Act 1965.

**Use case:** A startup extending an offer to a new hire needs a compliant offer letter with the correct salary structure, statutory deductions, and CTC breakdown.

**Output:** Offer Letter (.docx) · Salary Structure Annexure (CTC breakdown) · EPF/ESI registration checklist · Gratuity nomination form stub.

### 3. `employment-posh` — HR Policies + POSH

**Statutory authority:** POSH Act 2013 · POSH Rules 2013 · Internal Committee constitution · Section 21 Annual Report · DPDP Act 2023 (employee data · Data Fiduciary obligations).

**Use case:** A startup with >10 employees (or growing toward that threshold) needs a POSH Policy, Internal Committee constitution, and HR policy manual.

**Output:** POSH Policy (.docx) · Internal Committee constitution memo (.docx) · POSH Annual Report stub (Section 21) · HR Policy Manual (.docx) · Employee Data Protection Notice (DPDP Act 2023).

---

## Statutory overlays

| Statute | Applicability | Encoded in |
|---|---|---|
| Shops and Establishments Act (state) | All establishments | employment-standard |
| Industrial Employment (Standing Orders) Act 1946 | >100 employees | employment-standard |
| Payment of Wages Act 1936 | All employees | employment-standard, employment-offer |
| Minimum Wages Act 1948 | All employees | employment-offer |
| Income Tax Act 1961 (§17) | All employees | employment-offer |
| EPF & MP Act 1952 | >20 employees / voluntary | employment-offer |
| ESI Act 1948 | >10 employees (wage threshold) | employment-offer |
| Payment of Gratuity Act 1972 | >5 years continuous service | employment-offer |
| Payment of Bonus Act 1965 | >20 employees | employment-offer |
| POSH Act 2013 | >10 employees (mandatory) | employment-posh |
| DPDP Act 2023 | All employee data | employment-posh |

---

## POSH compliance

The POSH Act 2013 mandates that every workplace with 10 or more employees must:

1. **Adopt a POSH Policy** — defining sexual harassment, complaint procedure, and redressal mechanism
2. **Constitute an Internal Committee (IC)** — Presiding Officer (senior woman employee), at least 2 employee members, 1 external member (NGO / lawyer)
3. **File an Annual Report (Section 21)** — number of complaints received, disposed, pending

This plugin generates all three. The Internal Committee constitution memo includes the external member requirement — the startup must engage an external member; the plugin provides the appointment letter stub.

---

## DPDP Act 2023 overlay

The Digital Personal Data Protection Act 2023 applies to all employee data held by the company. The `employment-posh` skill generates:

- **Employee Data Protection Notice** — Data Fiduciary obligations, purpose limitation, retention periods, employee rights (access, correction, grievance)
- **Consent Notice language** — for processing employee personal data
- **Data retention schedule** — categories of employee data and their retention periods

---

## Sibling plugins

- `startup-india-founders-agreement-drafting` — Founders' Agreement · Exit + Vesting
- `startup-india-incorporation-drafting` — MoA · AoA · DSC/DIN · Section 10A
- `startup-india-isafe-drafting` — iSAFE (CCPS) · FEMA Rule 21 · FC-GPR
- `startup-india-sha-drafting` — Shareholders' Agreement · Entrenchment · RoFR/RoFO

---

## Disclaimer

Open-source infrastructure under MIT. Does not constitute legal advice. Employment documents should be reviewed by qualified counsel before execution.

---

## License

MIT — see [LICENSE](LICENSE). Engine credit: MemPalace v3.0.0 (MIT).
