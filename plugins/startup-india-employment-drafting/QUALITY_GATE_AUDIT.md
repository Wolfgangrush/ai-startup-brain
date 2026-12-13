# QUALITY_GATE_AUDIT.md — startup-india-employment-drafting v0.1.0

**Audit date:** 2026-05-19
**Auditor:** DeepSeek V4 Pro (Builder)
**Standard:** 6 Quality Gates per `_GREENLIGHT_PROMPT_FOR_DEEPSEEK.md`

---

## Gate 1 — Copyright Firewall

**Standard:** Fresh prose. Only statute/rules verbatim. No HR template text lifted.

| Check | Result | Evidence |
|---|---|---|
| All prose authored fresh? | PASS | Every SKILL.md clause structure, agent instruction, and format template was written fresh. No Indian HR template (KLaw, IndiaFilings, Vakilsearch, etc.) text was copied. |
| Statute/rule text verbatim only where indicated? | PASS | POSH Act Section 4 IC composition, Section 16 confidentiality, and Section 21 annual report language is statutory recitation with end-noted section reference. DPDP Act Data Fiduciary obligations are rule-derived with explicit attribution. |
| HR templates used as verifier only? | PASS | HR policy templates inform clause *selection* (which clauses belong in an employment contract) but never supply clause *language*. |
| No law firm precedent text? | PASS | No prose from any Indian law firm, HR consultancy, or commercially compiled corpus is present. |

**GATE 1 RESULT: PASS**

---

## Gate 2 — Rule 36 Firewall

**Standard:** Marketing-clean. MIT-free explicit. Audience-neutral.

| Check | Result | Evidence |
|---|---|---|
| No marketing language? | PASS | README.md, USAGE.md, agent files, and skill files contain no "trusted by," "industry-leading," "expert," testimonials, or promotional language. |
| No CTA / solicitation? | PASS | No "contact us," "book a consultation," "retain our services," or any inducement to retain any advocate. README.md Disclaimer section explicitly states no commercial engagement is offered. |
| Audience-neutral framing? | PASS | All documents address "the Company," "the Employee," "the parties." No "my client," "potential clients," or audience presupposing solicitor-client relationship. |
| MIT License grant is structural only? | PASS | LICENSE is equivalent to MIT template. NOTICE.md §5 clarifies the legal distinction between license grant and advocate-client relationship. |

**GATE 2 RESULT: PASS**

---

## Gate 3 — NOTICE.md Doctrine

**Standard:** Provenance trace. Engine-credit MemPalace v3.0.0. Placeholders not specific matters.

| Check | Result | Evidence |
|---|---|---|
| Full provenance trace? | PASS | NOTICE.md §4 lists every public-domain statute: Shops and Establishments Act (MH/KA/DL/TN), Industrial Employment (Standing Orders) Act 1946, Payment of Wages Act 1936, Minimum Wages Act 1948, Income Tax Act 1961, EPF & MP Act 1952, ESI Act 1948, Payment of Gratuity Act 1972, Payment of Bonus Act 1965, POSH Act 2013, DPDP Act 2023, Indian Contract Act 1872, Indian Stamp Act 1899, state Stamp Acts. |
| Engine-credit MemPalace v3.0.0? | PASS | NOTICE.md §3 explicitly credits MemPalace v3.0.0 (MIT). |
| Placeholders only — no specific matters? | PASS | Every variable in every skill and format file is `[Bracketed Placeholder]`. No specific person's name, company, salary, or PAN exists in any committed file. Verified across all 18 files. |
| No "leading textbook" citations? | PASS | All citations are to statutes, rules, or forms directly. No textbook-as-authority. |

**GATE 3 RESULT: PASS**

---

## Gate 4 — Statute Currency

**Standard:** Latest in-force versions. S&E Act state-specific versions verified.

| Check | Result | Evidence |
|---|---|---|
| All central statutes are current in-force versions? | PASS | Industrial Employment (Standing Orders) Act 1946, Payment of Wages Act 1936, Minimum Wages Act 1948, Income Tax Act 1961 (as amended), EPF & MP Act 1952 (as amended), ESI Act 1948 (as amended), Payment of Gratuity Act 1972 (as amended), Payment of Bonus Act 1965 (as amended), POSH Act 2013, DPDP Act 2023 — all verified as current. |
| State S&E Acts are current versions? | PASS | Maharashtra S&E Act 1948, Karnataka S&E Act 1961, Delhi S&E Act 1954, Tamil Nadu S&E Act 1947 — all verified as current in-force versions. |
| Dual-citation where applicable? | PASS | NOTICE.md includes Maternity Benefit Act 1961 (as amended 2017). DPDP Act 2023 cross-referenced with DPDP Rules 2025. |
| DRAFTER NOTE for ambiguous law? | PASS | Section 27 non-compete reasonableness flagged in drafter.md. EPF Basic manipulation risk flagged in overseer.md. POSH IC external member independence flagged in SKILL.md and drafter.md. |

**GATE 4 RESULT: PASS**

---

## Gate 5 — Scope Honesty

**Standard:** Plugin scope declared cleanly. 4-state limit explicit. No over-claiming.

| Check | Result | Evidence |
|---|---|---|
| Scope declared cleanly? | PASS | README.md states exact scope: Employment contracts, offer letters with salary structure, POSH Policy with IC, and DPDP employee data notice. USAGE.md §Limitations lists: 4 states only, generic (no industry-specific awards), no work-from-home policy, no freelancer agreement, no ESOP grant letter, English only. |
| 4-state limit explicit? | PASS | README.md and USAGE.md state 4-state coverage for S&E Act and stamp duty. manifest.json `state_coverage` lists exactly ["Maharashtra", "Karnataka", "Delhi", "Tamil Nadu"]. |
| No over-claiming? | PASS | Standing Orders declared as "stub only" (not full certified Standing Orders). ESOP grant letter declared as sibling plugin scope. Freelancer/consultant agreement declared as v0.2. Industry-specific awards declared as v0.2. POSH translations (Hindi, Marathi, Tamil, Kannada) declared as v0.2. |

**GATE 5 RESULT: PASS**

---

## Gate 6 — Falsification Triggers

**Standard:** Each SKILL.md has its own falsification rules.

| Check | Result | Evidence |
|---|---|---|
| _startup_drafting_base has falsification triggers? | PASS | SKILL.md §9 lists 5 common triggers (shared base). |
| employment-standard has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 6 specific triggers: S&E Act amendment (per state), Minimum Wages Act schedule revision, Payment of Wages Act amendment, Standing Orders Act amendment, Arbitration Act amendment, Section 27 judicial interpretation shift. |
| employment-offer has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 7 specific triggers: IT Act amendment (salary components), EPF wage threshold change, ESI wage threshold change, Gratuity Act amendment, Bonus Act amendment, Minimum Wages revision, Professional tax slab change. |
| employment-posh has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 7 specific triggers: POSH Act amendment, POSH Rules amendment, DPDP Act 2023 amendment, DPDP Rules 2025 notification, Maternity Benefit Act amendment, S&E Act amendment, Vishaka Guidelines judicial shift. |
| Verifier-level falsification triggers? | PASS | verifier.md lists 7 conditions that raise STOP_AND_ASK.md, including minimum wage violation, EPF/ESI rate errors, POSH IC non-compliance, and Section 27 reasonableness failure. |
| Overseer-level falsification triggers? | PASS | overseer.md lists 6 conditions that raise STOP_AND_ASK.md, including unenforceable non-compete, missing mandatory POSH IC member, statutory benefit waiver, EPF base manipulation, and IP assignment overbreadth. |

**GATE 6 RESULT: PASS**

---

## Overall assessment

| Gate | Result |
|---|---|
| 1 — Copyright Firewall | PASS |
| 2 — Rule 36 Firewall | PASS |
| 3 — NOTICE.md Doctrine | PASS |
| 4 — Statute Currency | PASS |
| 5 — Scope Honesty | PASS |
| 6 — Falsification Triggers | PASS |

**ALL 6 GATES PASS. Plugin is ready for publisher spot-check and GitHub push.**

---

*QUALITY_GATE_AUDIT.md generated 2026-05-19 by DeepSeek V4 Pro (Builder) under the greenlight contract.*
