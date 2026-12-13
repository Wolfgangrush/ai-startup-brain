# startup-india-incorporation-drafting

> **Open-source Claude-compatible plugin for drafting Indian private limited company incorporation documents.**
>
> Six-agent drafting pipeline · three case-type skills · MoA · AoA · DSC/DIN process · Section 10A commencement · 4-state stamp duty overlay.
>
> Released under MIT. Open infrastructure for the Indian startup community. No commercial engagement offered through this repository — see Disclaimer below.

---

## Table of contents

1. [What this plugin does](#what-this-plugin-does)
2. [Case-type skills](#case-type-skills)
3. [The 6-agent drafting pipeline](#the-6-agent-drafting-pipeline)
4. [Installation](#installation)
5. [Your first incorporation — walkthrough](#your-first-incorporation--walkthrough)
6. [Indian statutory overlays encoded](#indian-statutory-overlays-encoded)
7. [Stamp duty discipline](#stamp-duty-discipline)
8. [Sibling plugins](#sibling-plugins)
9. [Author and brand](#author-and-brand)
10. [Provenance and privilege statement](#provenance-and-privilege-statement)
11. [Disclaimer and Bar Council of India Rule 36 compliance](#disclaimer-and-bar-council-of-india-rule-36-compliance)
12. [License](#license)

---

## What this plugin does

This plugin lets a founder, startup lawyer, or company secretary point Claude at a set of incorporation facts and obtain:

- A complete **Memorandum of Association (MoA)** (.docx) per Companies Act 2013 Section 4 + Schedule I Table A-F
- A complete **Articles of Association (AoA)** (.docx) per Companies Act 2013 Section 5 + Schedule I
- A **DSC + DIN process guide** (.md) with MCA21 portal workflow
- A **Section 10A commencement declaration** (Form INC-20A stub)
- An **MCA21 filing checklist** with statutory fee computation
- A **Stamp Duty Cover Note** for MoA and AoA per Article 10 of the Indian Stamp Act 1899 (4 states)

The pipeline is six agents running in sequence, following the wolfgang_rush architecture pattern.

---

## Case-type skills

### 1. `incorporation-moa-aoa` — MoA + AoA (Private Limited)

**Statutory authority:** Companies Act 2013 Sections 4 and 5 · Schedule I (Tables A-F) · Companies (Incorporation) Rules 2014.

**Use case:** Incorporating a private limited company. The skill generates the MoA and AoA as separate `.docx` files, with Table A-F-compliant articles, customisable object clause, and 4-state stamp duty computation.

**Facts the skill asks for:** proposed company name (with 2 alternatives), registered office address and state, main objects (the business), ancillary objects, authorised share capital (number of shares, face value, class), first subscribers (names, addresses, shares taken), first directors (names, DINs if available, addresses), professional (CA/CS/advocate) assisting with incorporation.

**Output:** MoA (.docx) · AoA (.docx) · First Board Resolution stub · Stamp Duty Cover Note (4-state) · MCA21 filing checklist.

### 2. `incorporation-dsc-din` — DSC + DIN Process Guide

**Statutory authority:** Companies Act 2013 Section 153 · Companies (Appointment and Qualifications of Directors) Rules 2014 · MCA21 portal requirements.

**Use case:** Founders need step-by-step guidance on obtaining Digital Signature Certificates (DSC) and Director Identification Numbers (DIN) before filing for incorporation. This skill generates a process guide, not a legal document — it is an operational checklist.

**Facts the skill asks for:** director names, nationalities, PAN numbers, address proofs, certifying authority preference (eMudhra / Sify / NIC / etc.).

**Output:** DSC application process guide (.md) · DIN application process guide (.md) · Document checklist per director.

### 3. `incorporation-s10a` — Section 10A Commencement

**Statutory authority:** Companies Act 2013 Section 10A · Form INC-20A · MCA21 portal.

**Use case:** Post-incorporation, the company must file a declaration of commencement of business within 180 days. This skill generates the declaration stub. It also flags if the 180-day window is approaching or has passed.

**Facts the skill asks for:** company CIN, incorporation date, registered office verification status, bank account opening status, subscriber share capital receipt status.

**Output:** Section 10A declaration stub (.docx) · 180-day window computation · Late filing advisory (if applicable).

---

## The 6-agent drafting pipeline

### 1. `reader` — first agent
Reads every file in the case folder. Extracts incorporation facts with per-document audit log. Flags missing facts (company name not provided, first subscribers incomplete, etc.) and halts if critical information is unsupplied.

### 2. `format` — second agent
Loads the case-type skill template. Maps extracted facts into MoA/AoA format placeholders per Table A-F. Computes stamp duty per Article 10 for each of the 4 states. Structures the object clause per MCA conventions.

### 3. `drafter` — third agent
Writes the MoA and AoA as `.docx` files. Name Clause, Registered Office Clause, Object Clause (Main + Ancillary + Other), Liability Clause, Capital Clause, Subscription Clause (MoA). Table A-F articles with customisations (AoA). First Board Resolution stub.

### 4. `verifier` — fourth agent
Anti-hallucination firewall. Verifies company name availability format, object clause against MCA Guidelines for Object Clause, subscriber details against PAN/DIN, stamp duty computation against state schedules. Flags any clause that does not conform to Table A-F.

### 5. `refiner` — fifth agent
Applies Verifier flags. Polishes language. Enforces MCA-compliant formatting (A4, Times New Roman 12, 1.5 spacing). Rule 36 firewall check.

### 6. `overseer` — sixth agent
Reads the polished MoA/AoA with RoC examiner lens. Flags grounds for rejection: object clause too broad or too narrow, name clause ambiguous, capital clause inconsistent with stamp duty, subscriber details incomplete. Writes `opposing-notes.md`.

---

## Installation

```bash
git clone https://github.com/wolfgang-rush/startup-india-incorporation-drafting.git
cd startup-india-incorporation-drafting
```

---

## Your first incorporation — walkthrough

1. Create a case folder: `mkdir ~/incorporation-acme/`
2. Add your facts file: `~/incorporation-acme/facts.md`
3. In Claude Code, type: `draft incorporation moa aoa`
4. The Reader walks the folder and extracts facts
5. Output: MoA.docx, AoA.docx, Stamp-Duty-Cover-Note.md

---

## Indian statutory overlays encoded

| Overlay | Statute / Rule | Encoded in |
|---|---|---|
| MoA structure | Companies Act 2013 §4 + Schedule I Table A | MoA/AoA skill |
| AoA structure | Companies Act 2013 §5 + Schedule I Table F | MoA/AoA skill |
| Object clause | Companies Act 2013 §4(1)(c) + MCA Guidelines | MoA/AoA skill |
| Authorised capital | Companies Act 2013 §4(1)(e) | MoA/AoA skill |
| First subscribers | Companies Act 2013 §4(1)(f) | MoA/AoA skill |
| DIN | Companies Act 2013 §153 + Rules 2014 | DSC/DIN skill |
| DSC | Information Technology Act 2000 §3 + Certifying Authorities Rules | DSC/DIN skill |
| Section 10A | Companies Act 2013 §10A + Form INC-20A | Section 10A skill |
| Stamp duty on MoA/AoA | Indian Stamp Act 1899 Article 10 + state schedules | All skills |

---

## Stamp duty discipline

v0.1 covers **4 states** only: Maharashtra, Karnataka, Delhi, Tamil Nadu.

| State | Article | MoA stamp duty | AoA stamp duty |
|---|---|---|---|
| Maharashtra | Article 10 | Rs. 500 (authorised capital ≤ Rs. 1,00,000) | Rs. 500 |
| Karnataka | Article 10 | Per authorised capital slab | Rs. 200 |
| Delhi | Article 10 | Per authorised capital slab | Rs. 500 |
| Tamil Nadu | Article 10 | Per authorised capital slab | Rs. 300 |

The remaining 24 states and UTs are v0.2 scope.

---

## Sibling plugins

- `startup-india-founders-agreement-drafting` — Founders' Agreement · Exit + Vesting
- `startup-india-isafe-drafting` — iSAFE (CCPS) · FEMA Rule 21
- `startup-india-sha-drafting` — Shareholders' Agreement · Entrenchment (§5)
- `startup-india-employment-drafting` — Employment · Offer letters · POSH

---

## Author and brand

**wolfgang_rush** — publisher. **Rushikesh R. Mahajan** — accountable advocate.

---

## Provenance and privilege statement

See [NOTICE.md](NOTICE.md). Engine credit: MemPalace v3.0.0 (MIT).

---

## Disclaimer and Bar Council of India Rule 36 compliance

This plugin is published as **open-source infrastructure** released free of cost under the MIT License. It contains procedural skeletons mandated by statute (Companies Act 2013, Indian Stamp Act 1899) and formatting conventions. It does not contain privileged client communication, any commercial offering, or any solicitation of legal services. The plugin does not constitute legal advice. Incorporation documents should be reviewed by a qualified professional before filing with the RoC.

---

## License

MIT — see [LICENSE](LICENSE).
