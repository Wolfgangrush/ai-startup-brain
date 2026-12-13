# startup-india-sha-drafting

> **Open-source Claude-compatible plugin for drafting Shareholders' Agreements for Indian startups.**
>
> Six-agent drafting pipeline · Entrenchment clauses (Companies Act 2013 Section 5) · Indian RoFR/RoFO · Tag-along/Drag-along · Section 42 Private Placement · FEMA overlay · 4-state stamp duty.
>
> Released under MIT. Open infrastructure for the Indian startup community.

---

## Table of contents

1. [What this plugin does](#what-this-plugin-does)
2. [Case-type skills](#case-type-skills)
3. [The 6-agent drafting pipeline](#the-6-agent-drafting-pipeline)
4. [Entrenchment (Section 5)](#entrenchment-section-5)
5. [Stamp duty discipline](#stamp-duty-discipline)
6. [Sibling plugins](#sibling-plugins)
7. [Disclaimer](#disclaimer)
8. [License](#license)

---

## What this plugin does

This plugin generates Shareholders' Agreements (SHA) for Indian private limited companies — the constitution-level document governing the relationship between shareholders after investment. It covers:

- **Standard SHA** — for early-stage startups with founders only (pre-investment, or post-seed)
- **Investment SHA** — for startups with external investors (angel, VC, strategic), with FEMA overlay for foreign investors

The SHA sits above the Founders' Agreement and the AoA. It governs voting, transfer, board composition, reserved matters, information rights, and exit.

---

## Case-type skills

### 1. `sha-standard` — Shareholders' Agreement (Standard)

**Statutory authority:** Companies Act 2013 Sections 5 (Entrenchment), 42 (Private Placement), 58 (Rectification of Register) · Indian Contract Act 1872 · Specific Relief Act 1963 · Arbitration and Conciliation Act 1996.

**Use case:** A startup with founders (and possibly early angel investors) formalises shareholder rights. No institutional investor. No FEMA.

**Output:** SHA (.docx) · Deed of Adherence (.docx) · Entrenchment Clause Annexure · RoFR/RoFO Annexure · Board Resolution stub (MGT-14) · Stamp Duty Cover Note (4-state).

### 2. `sha-investment` — SHA + Investment (Series Seed / Series A)

**Statutory authority:** All SHA-STANDARD anchors + SEBI (AIF) Regulations 2012 · FEM (Non-Debt Instruments) Rules 2019 · Form FC-GPR · FMV per Rule 21.

**Use case:** An institutional investor (VC fund, AIF, foreign investor) is investing. The SHA includes investor-protective provisions: board seat, reserved matters, information rights, anti-dilution, liquidation preference, exit rights.

**Output:** All SHA-STANDARD outputs + Investor Schedule · Reserved Matters Schedule · FEMA Compliance Note · FC-GPR stub (foreign investors) · FMV Annexure.

---

## The 6-agent drafting pipeline

Same pipeline pattern as the sibling plugins. The Drafter is particularly constrained here — SHA clauses are the most negotiated in startup practice, and the Drafter must author fresh prose for every protective provision, not reproduce standard-form VC precedents.

---

## Entrenchment (Section 5)

Section 5 of the Companies Act 2013 allows the AoA to contain "entrenched provisions" — provisions that can only be amended by a higher threshold (typically 75-90% shareholder approval + Board approval) rather than a simple special resolution. The SHA typically includes a covenant that the AoA will be amended to entrench specified provisions, and that the parties will vote their shares to maintain the entrenchment.

This plugin generates the entrenchment clause and an AoA amendment stub.

---

## Stamp duty discipline

v0.1 covers 4 states. The SHA is typically stamped under Article 5 (Agreement) of the Indian Stamp Act 1899. If the SHA includes a share transfer, ad valorem duty may apply.

---

## Sibling plugins

- `startup-india-founders-agreement-drafting` — Founders' Agreement · Exit + Vesting
- `startup-india-incorporation-drafting` — MoA · AoA · DSC/DIN · Section 10A
- `startup-india-isafe-drafting` — iSAFE (CCPS) · FEMA Rule 21 · FC-GPR
- `startup-india-employment-drafting` — Employment · Offer letters · POSH

---

## Disclaimer

Open-source infrastructure under MIT. Does not constitute legal advice. SHAs should be reviewed by qualified counsel before execution.

---

## License

MIT — see [LICENSE](LICENSE). Engine credit: MemPalace v3.0.0 (MIT).
