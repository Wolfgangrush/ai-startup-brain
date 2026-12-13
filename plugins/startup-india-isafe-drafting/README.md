# startup-india-isafe-drafting

> **Open-source Claude-compatible plugin for drafting iSAFE instruments (CCPS structure) for Indian startups.**
>
> Six-agent drafting pipeline · INR and foreign investment routes · Companies Act 2013 Section 42 Private Placement · FEMA Rule 21 FMV computation · FC-GPR filing stub · FEMA currency-watch.
>
> Released under MIT. Open infrastructure for the Indian startup community.

---

## Table of contents

1. [What this plugin does](#what-this-plugin-does)
2. [Why CCPS, not SAFE](#why-ccps-not-safe)
3. [Case-type skills](#case-type-skills)
4. [The 6-agent drafting pipeline](#the-6-agent-drafting-pipeline)
5. [FEMA currency-watch](#fema-currency-watch)
6. [Stamp duty discipline](#stamp-duty-discipline)
7. [Sibling plugins](#sibling-plugins)
8. [Disclaimer](#disclaimer)
9. [License](#license)

---

## What this plugin does

This plugin generates iSAFE (India Simple Agreement for Future Equity) instruments structured as **Compulsorily Convertible Preference Shares (CCPS)** — the legally valid form of the SAFE in India. It covers:

- **INR investment route** — iSAFE between an Indian startup and an Indian angel/VC investor
- **Foreign investment route** — iSAFE with FEMA Rule 21 FMV computation, FC-GPR filing stub, and RBI Master Direction compliance

The output includes the iSAFE instrument, CCPS term sheet, PAS-3 return of allotment stub, MGT-14 board resolution stub, FC-GPR stub (foreign route), and 4-state stamp duty computation.

---

## Why CCPS, not SAFE

A standard YC SAFE (Simple Agreement for Future Equity) is a US-Delaware instrument. It is **not directly enforceable in India** for two reasons:

1. **Companies Act 2013** — any issuance of shares must comply with Section 42 (Private Placement) or Section 62 (Preferential Allotment). A standard SAFE that "converts at the next priced round" does not fit neatly into either.
2. **FEMA** — any foreign investment must be in equity shares or CCPS (or instruments fully and mandatorily convertible into equity). A SAFE that is not mandatorily convertible may violate FEMA.

The Indian solution is the **iSAFE structured as CCPS**: preference shares that are compulsorily and mandatorily convertible into equity shares upon the occurrence of specified trigger events (next priced round, dissolution, or long-stop date). This structure was pioneered by 100X.VC and has become the Indian startup standard.

---

## Case-type skills

### 1. `isafe-inr` — iSAFE (CCPS) — INR Investment

**Statutory authority:** Companies Act 2013 Sections 42 (Private Placement), 62(1)(c) (Preferential Allotment) · Companies (Share Capital and Debentures) Rules 2014 Rule 13 · Form PAS-3 · Form MGT-14 · Indian Stamp Act 1899.

**Use case:** An Indian angel investor or Indian VC fund is investing in an Indian startup via iSAFE. No FEMA implications.

**Output:** iSAFE Instrument (.docx) · CCPS Term Sheet (.docx) · PAS-3 stub · MGT-14 Board Resolution stub · FMV Valuation Annexure · Stamp Duty Cover Note (4-state).

### 2. `isafe-foreign` — iSAFE (CCPS) — Foreign Investment

**Statutory authority:** All of the above + FEM (Non-Debt Instruments) Rules 2019 Rule 21 · Form FC-GPR (FIRMS portal) · RBI Master Direction on Foreign Investment in India.

**Use case:** A foreign angel, foreign VC, or foreign institutional investor is investing in an Indian startup via iSAFE. Requires FMV computation, FC-GPR filing, and sectoral cap check.

**Output:** All INR outputs + FC-GPR Filing Stub · FEMA Compliance Note · Sectoral Cap Check.

---

## The 6-agent drafting pipeline

### 1. `reader` — extracts investment facts, investor details, FMV data
### 2. `format` — maps facts into iSAFE template, computes FMV, validates Section 42 cap
### 3. `drafter` — writes the iSAFE instrument as .docx with CCPS conversion mechanics
### 4. `verifier` — anti-hallucination firewall, FMV computation verification, FEMA check
### 5. `refiner` — polishes language, enforces formatting, Rule 36 firewall
### 6. `overseer` — investor counsel lens, flags weak conversion mechanics, enforceability risks

---

## FEMA currency-watch

Pursuant to Rule 8 of the greenlight build plan, every FEMA-touching skill file includes:

> **Currency last verified: 2026-05-19**

If the currency date is more than 6 months stale, the skill fires a falsification trigger and alerts the user that the RBI Master Direction may have changed.

The `fema-rules` agent in the AI Startup Firm shell performs the daily check once the shell is built (Phase 3).

---

## Stamp duty discipline

v0.1 covers 4 states: Maharashtra, Karnataka, Delhi, Tamil Nadu.

| State | Article | iSAFE stamp duty |
|---|---|---|
| Maharashtra | Article 5 (Agreement) or Article 27 (Debenture) | Rs. 100 / ad valorem |
| Karnataka | Article 5 / Article 27 | Rs. 200 / ad valorem |
| Delhi | Article 5 / Article 27 | Rs. 50 / ad valorem |
| Tamil Nadu | Article 5 / Article 27 | Rs. 20 / ad valorem |

CCPS instruments may attract stamp duty as "debentures" (Article 27) rather than "agreements" (Article 5). The plugin computes both and flags the ambiguity. The user should confirm with the state Stamp Office.

---

## Sibling plugins

- `startup-india-founders-agreement-drafting` — Founders' Agreement · Exit + Vesting
- `startup-india-incorporation-drafting` — MoA · AoA · DSC/DIN · Section 10A
- `startup-india-sha-drafting` — Shareholders' Agreement · Entrenchment (§5) · RoFR/RoFO
- `startup-india-employment-drafting` — Employment · Offer letters · POSH

---

## Disclaimer

This plugin is open-source infrastructure under MIT. It does not constitute legal advice. iSAFE instruments should be reviewed by a qualified advocate before execution. FEMA compliance is the responsibility of the company and its authorised dealer bank.

---

## License

MIT — see [LICENSE](LICENSE). Engine credit: MemPalace v3.0.0 (MIT).
