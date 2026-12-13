---
name: founder-agreement-standard
description: Draft a Founders' Agreement for an Indian startup (2-4 co-founders). Covers equity split, roles, vesting schedule, IP assignment to company, confidentiality, non-compete (Section 27 reasonableness), and Indian arbitration clause (Arbitration Act 1996). Produces .docx with Stamp Duty Cover Note for 4 states. Auto-fires on "draft founders agreement standard" or "founder agreement draft" or "founders agreement".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Founders' Agreement (Standard) — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md`

## Case-type metadata

```yaml
case_type_line: FOUNDERS' AGREEMENT
case_short_code: FA-STD
statutory_anchors:
  - Indian Contract Act 1872
  - Specific Relief Act 1963
  - Arbitration and Conciliation Act 1996 (Section 12(5) + Schedule VII)
  - Companies Act 2013 (Sections 4, 5, 10A, 56)
  - Copyright Act 1957 (Section 19)
  - Indian Stamp Act 1899 (Article 5 + state schedules)
jurisdiction: India
state_coverage: [Maharashtra, Karnataka, Delhi, Tamil Nadu]
max_founders: 4
```

## Case-type specifics

The Founders' Agreement is the foundational contract between co-founders. It governs the relationship before and after incorporation. It is not a Shareholders' Agreement (which comes later, post-investment, and is covered by the SHA plugin). It is also not employment contracts (covered by the employment plugin).

### Section-by-section overrides (against _startup_drafting_base Section 1)

| # | Section | Founder Agreement specifics |
|---|---|---|
| 1 | Cover Page | "FOUNDERS' AGREEMENT" centred. Parties listed. Date placeholder. |
| 3 | Party Details | Full legal name, residential address, email for notices, PAN (optional), DIN (if post-incorporation). |
| 4 | Recitals | 3-5 WHEREAS: (1) founders developing business concept, (2) desire to formalise relationship, (3) intend to incorporate / have incorporated Company, (4) IP created pre-incorporation, (5) Section 10A declaration if incorporated. |
| 5 | Definitions | Company, Business, Founders, Equity Shares, Vesting, Cliff, Good Leaver, Bad Leaver, IP, Confidential Information. Cross-ref Companies Act for "Equity Shares." |
| 6 | Operative Clauses | See clause-by-clause below. |
| 7 | Schedules | Schedule 1: Vesting Schedule. Schedule 2: IP Asset Registry. Schedule 3: Cap Table (if incorporated). |
| 8 | Execution | All founders sign. Two witnesses each. Date and place of execution. |

### Operative clauses (Section 6)

| Clause | Heading | What it covers |
|---|---|---|
| 1 | Equity Split and Capital Contribution | Each founder's equity percentage. Initial capital contribution (cash / IP / sweat). Shares fully paid-up. |
| 2 | Roles and Responsibilities | Each founder's role (CEO, CTO, COO, etc.). Decision-making: unanimous for (a) equity issuance, (b) debt > Rs. X, (c) sale of business, (d) change of business line, (e) appointment/removal of directors. Majority for operations. |
| 3 | Vesting Schedule | Cliff period (standard: 12 months). Total vesting period (standard: 48 months). Monthly vesting after cliff. Acceleration on (a) change of control, (b) founder removal without cause. |
| 4 | Intellectual Property Assignment | Each founder assigns all IP created for the business to the Company (or to be held in trust pending incorporation). Copyright Act 1957 Section 19 mandatory terms: assignment must specify work, rights assigned, territory, duration, royalty/consideration. Pre-incorporation IP listed in Schedule 2. |
| 5 | Founder Departure (Leaver Provisions) | Good Leaver: voluntary exit with notice, death, permanent disability. Bad Leaver: removal for cause, breach, fraud, conviction. Good Leaver: vested shares retained, unvested cancelled. Bad Leaver: all shares (vested + unvested) transferred to remaining founders at FMV or nominal value (specify). |
| 6 | Transfer Restrictions | No transfer of shares without Board approval + other founders' consent. RoFR for existing founders (pro-rata). 90-day transfer window. |
| 7 | Confidentiality | All business information, IP, customer data, financials. Survives termination/exit for 3 years. |
| 8 | Non-Compete | Reasonableness-tested per Indian Contract Act 1872 Section 27. Geographic scope: India. Duration: 12 months post-exit. Scope: directly competing business only. NOT a blanket restraint (void under Section 27). |
| 9 | Non-Solicitation | No solicitation of employees, contractors, customers for 12 months post-exit. |
| 10 | Dispute Resolution | Arbitration per Arbitration and Conciliation Act 1996. Seat: [Mumbai / Bengaluru / Delhi / Chennai]. Section 12(5) + Schedule VII arbitrator eligibility. |
| 11 | Governing Law | Laws of India. Courts of [Arbitration Seat] have jurisdiction for interim relief under Section 9 of the Arbitration Act. |
| 12 | General Provisions | Entire agreement, amendment in writing, severability, no waiver, notices by email + registered post. |

### Non-compete reasonableness test (Section 27 Indian Contract Act)

The Drafter applies the following test to every non-compete clause:

1. **Geographic scope** — must be limited to India (or a region of India). Global non-compete = void.
2. **Duration** — must be reasonable. 12 months post-exit is the standard for founders. >24 months likely void.
3. **Scope** — must be limited to the company's actual business. "Any technology business" = void. "SaaS analytics for Indian MSMEs" = specific and reasonable.
4. **Consideration** — the non-compete is part of the overall agreement consideration. The Drafter does not insert a separate "non-compete fee" clause unless the user's facts support it.

If the user's facts specify a non-compete that fails any limb, the Drafter flags it in the output with:

> `[DRAFTER NOTE: Non-compete clause may be unenforceable under Section 27 of the Indian Contract Act 1872. Reason: <limb that fails>. The clause has been drafted to the narrowest reasonable scope. User should have it reviewed by counsel.]`

---

## Limitation note

Founders' Agreements are pre-incorporation or early post-incorporation documents. There is no statutory limitation period for entering into one. However, if the agreement is being entered into post-incorporation and post-fundraising, the Drafter inserts a recital to that effect to avoid conflict with existing SHA / SSA.

---

## Falsification triggers

1. **Arbitration Act amendment** → re-validate Section 12(5) + Schedule VII language
2. **Copyright Act amendment** to Section 19 → re-validate IP assignment clause
3. **Indian Contract Act Section 27 judicial interpretation shift** → re-validate non-compete reasonableness test
4. **Stamp Act schedule change** in any of 4 states → flag + re-compute
5. **Companies Act Section 10A amendment** → re-validate commencement declaration
6. **Companies (Share Capital) Rules amendment** to Section 56 → re-validate sweat equity logic
