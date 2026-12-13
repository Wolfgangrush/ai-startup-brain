# startup-india-founders-agreement-drafting

> **Open-source Claude-compatible plugin for drafting Indian startup founders' agreements.**
>
> Six-agent drafting pipeline · two case-type skills · 4-state stamp duty overlay · Indian Contract Act + Companies Act + Copyright Act statutory grounding.
>
> Released under MIT. Open infrastructure for the Indian startup community. No commercial engagement offered through this repository — see Disclaimer below.

---

## Table of contents

1. [What this plugin does](#what-this-plugin-does)
2. [Case-type skills](#case-type-skills)
3. [The 6-agent drafting pipeline](#the-6-agent-drafting-pipeline)
4. [Installation](#installation)
5. [Your first founders' agreement — walkthrough](#your-first-founders-agreement--walkthrough)
6. [Indian statutory overlays encoded](#indian-statutory-overlays-encoded)
7. [Stamp duty discipline](#stamp-duty-discipline)
8. [Sibling plugins](#sibling-plugins)
9. [Author and brand](#author-and-brand)
10. [Provenance and privilege statement](#provenance-and-privilege-statement)
11. [Disclaimer and Bar Council of India Rule 36 compliance](#disclaimer-and-bar-council-of-india-rule-36-compliance)
12. [License](#license)

---

## What this plugin does

This plugin lets a founder, startup lawyer, or company secretary point Claude at a set of co-founder facts and obtain:

- A complete **Founders' Agreement** (.docx) with Indian Contract Act 1872 grounding, Indian arbitration clause (Arbitration and Conciliation Act 1996), and 4-state stamp duty computation
- A **Co-founder Exit + Vesting Schedule** with Companies Act 2013 Section 56 sweat equity compliance and Income Tax Act 1961 perquisite tax treatment
- An **IP Assignment Deed** with Copyright Act 1957 Section 19 mandatory assignment terms
- A **Stamp Duty Cover Note** computing applicable stamp duty under Article 5 (Agreement) of the Indian Stamp Act 1899 for Maharashtra, Karnataka, Delhi, and Tamil Nadu

The pipeline is six agents running in sequence, following the wolfgang_rush architecture pattern established in the Supreme Court drafting plugin.

---

## Case-type skills

### 1. `founder-agreement-standard` — Founders' Agreement (2-4 co-founders)

**Statutory authority:** Indian Contract Act 1872 · Specific Relief Act 1963 · Arbitration and Conciliation Act 1996 Section 12(5) + Schedule VII · Indian Stamp Act 1899 + state schedules.

**Use case:** Two to four co-founders formalising their relationship before or shortly after incorporation. Covers equity split, role definition, decision-making, IP assignment to the company, founder departure scenarios, and dispute resolution.

**Facts the skill asks for:** co-founder names and equity percentages, company name (if incorporated) or proposed name, roles and responsibilities, vesting schedule parameters (cliff period, total vesting period, acceleration triggers), IP created pre-incorporation, governing law and arbitration seat.

**Output:** complete Founders' Agreement with: Party Details · Recitals · Equity Split and Capital Contribution · Roles and Decision-Making · Vesting Schedule · IP Assignment · Confidentiality · Non-Compete (reasonableness-tested per Indian Contract Act Section 27) · Dispute Resolution (Arbitration Act 1996 compliant) · Governing Law · Stamp Duty Cover Note (4-state).

### 2. `founder-exit-vesting` — Co-founder Exit + Vesting

**Statutory authority:** Companies Act 2013 Section 56 (sweat equity shares) · Income Tax Act 1961 Section 17(2)(vi) (perquisite tax on ESOP) · Companies (Share Capital and Debentures) Rules 2014 · Indian Stamp Act 1899.

**Use case:** A co-founder is departing (voluntary or involuntary). The skill generates the exit documentation — share transfer, vesting acceleration/cancellation, sweat equity treatment, tax withholding advisory, and release.

**Facts the skill asks for:** departing founder name, departure reason (good leaver / bad leaver), shares held (vested and unvested), vesting schedule status at departure date, any acceleration triggers, fair market value of shares, company's current cap table.

**Output:** Exit Deed · Share Transfer Form (SH-4 stub) · Vesting Cancellation Notice · Tax Withholding Advisory (perquisite tax under Section 17(2)(vi)) · Board Resolution stub · Stamp Duty Cover Note (4-state).

---

## The 6-agent drafting pipeline

### 1. `reader` — first agent
Reads every file in the case folder. Extracts co-founder facts with per-document audit log. Identifies which documents map to annexure slots. Flags missing information (no vesting schedule parameters provided, no IP description, etc.) and halts if required facts are unsupplied.

### 2. `format` — second agent
Loads the case-type skill template. Maps extracted facts into format placeholders. Computes stamp duty per Article 5 for each of the 4 states. Selects the appropriate arbitration seat.

### 3. `drafter` — third agent
Writes the actual agreement. Party Details · Recitals · Equity Split · Roles · Vesting Schedule · IP Assignment clause (§19 Copyright Act compliant) · Confidentiality · Non-Compete (Indian Contract Act Section 27 reasonableness test) · Dispute Resolution (Arbitration Act 1996 §12(5) + Schedule VII) · Governing Law · Execution Block.

### 4. `verifier` — fourth agent
Anti-hallucination firewall. Flags fabricated dates, mis-cited sections, orphan annexure markers, unsupported assertions. Verifies every statutory citation traces to public-domain primary source. Checks stamp duty computation against state Stamp Act schedules.

### 5. `refiner` — fifth agent
Applies Verifier flags. Polishes language to Indian contract-drafting register (plain English, no AI-style markers, no marketing language). Enforces formatting: A4, Times New Roman 12, 1.5 line spacing. Rule 36 firewall check.

### 6. `overseer` — sixth agent
Reads the polished draft with opposing-counsel lens. Flags weak clauses, attackable definitions, missing limbs, contradictory recitals. Writes `opposing-notes.md` for the founder's lawyer to harden before execution.

---

## Installation

```bash
# Clone into your Claude Code plugins directory
git clone https://github.com/wolfgang-rush/startup-india-founders-agreement-drafting.git
cd startup-india-founders-agreement-drafting
```

The plugin is discovered automatically by Claude Code when placed in the plugins directory.

---

## Your first founders' agreement — walkthrough

1. Create a case folder: `mkdir ~/founders-agreement-acme/`
2. Add your facts file: `~/founders-agreement-acme/facts.md` with co-founder names, equity split, roles, vesting parameters, and IP description
3. In Claude Code, type: `draft founders agreement standard`
4. The Reader walks the folder, extracts facts, flags missing information
5. When the pipeline completes, your `.docx` files are in the case folder

---

## Indian statutory overlays encoded

| Overlay | Statute / Rule | Encoded in |
|---|---|---|
| Equity split + contract formation | Indian Contract Act 1872 | Founder Agreement skill |
| Specific performance | Specific Relief Act 1963 | Founder Agreement skill |
| Arbitration clause | Arbitration and Conciliation Act 1996 §12(5) + Schedule VII | Founder Agreement skill |
| Sweat equity shares | Companies Act 2013 §56 | Exit + Vesting skill |
| Perquisite tax on ESOP | Income Tax Act 1961 §17(2)(vi) | Exit + Vesting skill |
| IP assignment | Copyright Act 1957 §19 | Founder Agreement skill (IP clause) |
| Stamp duty (4 states) | Indian Stamp Act 1899 + state schedules | Both skills (Cover Note) |
| Section 10A commencement | Companies Act 2013 §10A | Recitals (declaration stub) |
| Non-compete reasonableness | Indian Contract Act 1872 §27 | Founder Agreement skill |

---

## Stamp duty discipline

v0.1 covers **4 states** only: Maharashtra, Karnataka, Delhi, Tamil Nadu.

| State | Article | Duty payable |
|---|---|---|
| Maharashtra | Article 5 (Agreement) | Rs. 100 (if not otherwise provided) |
| Karnataka | Article 5 (Agreement) | Rs. 200 (agreement not specified) |
| Delhi | Article 5 (Agreement) | Rs. 50 |
| Tamil Nadu | Article 5 (Agreement) | Rs. 20 |

The remaining 24 states and Union Territories are v0.2 scope. Each output carries a "Stamp Duty Payable" footer with the 4-state computation. The user selects the applicable state at draft time.

---

## Sibling plugins

- `startup-india-incorporation-drafting` — MoA · AoA · DSC/DIN · Section 10A
- `startup-india-isafe-drafting` — iSAFE (CCPS) · FEMA Rule 21 · FC-GPR
- `startup-india-sha-drafting` — Shareholders' Agreement · Entrenchment (§5) · RoFR/RoFO
- `startup-india-employment-drafting` — Employment contracts · Offer letters · POSH-wrapped HR policies

All plugins are part of the **AI Startup Firm India v0.1** vertical under wolfgang_rush.

---

## Author and brand

**wolfgang_rush** — publisher. **Rushikesh R. Mahajan** — accountable advocate.

This plugin is part of the wolfgang_rush legal-tech family: open-source drafting infrastructure for the Indian legal community.

---

## Provenance and privilege statement

See [NOTICE.md](NOTICE.md) for the full provenance trace, engine-credit to MemPalace v3.0.0 (MIT), public-domain authority citations, and the legal distinction between privileged client communication and public procedural knowledge.

---

## Disclaimer and Bar Council of India Rule 36 compliance

This plugin is published as **open-source infrastructure** released free of cost under the MIT License. It contains:

- Procedural skeletons mandated by statute (Companies Act 2013, Indian Contract Act 1872, Arbitration Act 1996, Indian Stamp Act 1899)
- Formatting conventions for Indian legal documents
- Statutory references (public domain)
- Generic placeholders only — no specific person's name, no specific company, no specific date

It does **not** contain: any client's confidential information, any privileged communication, any solicitation of legal services, any commercial offering, or any inducement to retain any advocate.

The plugin does not constitute legal advice. Founders should have their agreements reviewed by a qualified advocate before execution.

---

## License

MIT — see [LICENSE](LICENSE).

Engine credit: MemPalace v3.0.0 (MIT) — upstream memory and agent infrastructure.
