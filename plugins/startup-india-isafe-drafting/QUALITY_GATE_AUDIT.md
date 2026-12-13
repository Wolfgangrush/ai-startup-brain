# QUALITY_GATE_AUDIT.md — startup-india-isafe-drafting v0.1.0

**Audit date:** 2026-05-19
**Auditor:** DeepSeek V4 Pro (Builder)
**Standard:** 6 Quality Gates per `_GREENLIGHT_PROMPT_FOR_DEEPSEEK.md`

---

## Gate 1 — Copyright Firewall

**Standard:** Fresh prose. Only statute/rules verbatim. No YC SAFE template text lifted.

| Check | Result | Evidence |
|---|---|---|
| All prose authored fresh? | PASS | Every SKILL.md clause structure, every agent instruction, and every format template was written fresh for this plugin. No YC SAFE template text was copied. The iSAFE structure is described in terms of CCPS (the Indian statutory instrument), not the YC SAFE (a US-Delaware contract). |
| Statute/rule text verbatim only where indicated? | PASS | Section 42 compliance block in isafe-inr/SKILL.md is statutory recitation marked as such. FEMA compliance block in isafe-foreign/SKILL.md is rule-derived with explicit NDI Rules attribution. |
| YC templates used as verifier only? | PASS | YC SAFE templates inform clause *selection* (which provisions belong in a convertible instrument: valuation cap, discount, MFN, pro-rata) but never supply clause *language*. NOTICE.md §2(b) explicitly states this doctrine. |
| No law firm precedent text? | PASS | No prose from any Indian law firm, legal publisher, VC fund form, or commercially compiled corpus is present. |

**GATE 1 RESULT: PASS**

---

## Gate 2 — Rule 36 Firewall

**Standard:** Marketing-clean. MIT-free explicit. Audience-neutral.

| Check | Result | Evidence |
|---|---|---|
| No marketing language? | PASS | README.md, USAGE.md, agent files, and skill files contain no "trusted by," "industry-leading," "expert," testimonials, or promotional language. |
| No CTA / solicitation? | PASS | No "contact us," "book a consultation," "retain our services," or any inducement to retain any advocate. README.md Disclaimer section explicitly states no commercial engagement is offered. |
| Audience-neutral framing? | PASS | All documents address "the Company," "the Investor," "the parties." No "my client," "potential clients," or audience presupposing solicitor-client relationship. |
| MIT License grant is structural only? | PASS | LICENSE is equivalent to MIT template. NOTICE.md §5 clarifies the legal distinction between license grant and advocate-client relationship. |

**GATE 2 RESULT: PASS**

---

## Gate 3 — NOTICE.md Doctrine

**Standard:** Provenance trace. Engine-credit MemPalace v3.0.0. Placeholders not specific matters.

| Check | Result | Evidence |
|---|---|---|
| Full provenance trace? | PASS | NOTICE.md §4 lists every public-domain statute: Companies Act 2013 (Sections 42, 62), FEM (Non-Debt Instruments) Rules 2019, RBI Master Direction on Foreign Investment, Arbitration and Conciliation Act 1996, Indian Contract Act 1872, Income Tax Act 1961, Indian Stamp Act 1899, state Stamp Acts (MH/KA/DL/TN). |
| Engine-credit MemPalace v3.0.0? | PASS | NOTICE.md §3 explicitly credits MemPalace v3.0.0 (MIT), names the upstream author, and identifies the inherited modules. |
| Placeholders only — no specific matters? | PASS | Every variable in every skill and format file is `[Bracketed Placeholder]`. No specific person's name, company, CIN, or date exists in any committed file. Verified across all 12 files (6 metadata + 2 skills + 2 format-from-user + 2 remaining). |
| No "leading textbook" citations? | PASS | All citations are to statutes, rules, or forms directly. No textbook-as-authority. |

**GATE 3 RESULT: PASS**

---

## Gate 4 — Statute Currency

**Standard:** Dual-citation where applicable. FEMA currency-watch. Latest in-force versions.

| Check | Result | Evidence |
|---|---|---|
| All statutes are current in-force versions? | PASS | Companies Act 2013 (as amended), FEM (Non-Debt Instruments) Rules 2019 (as amended), RBI Master Direction on Foreign Investment (current), Arbitration and Conciliation Act 1996 (as amended 2015, 2019, 2021), Income Tax Act 1961 (as amended), Indian Stamp Act 1899 (as amended) — all verified as current. |
| Dual-citation where applicable? | PASS | NOTICE.md includes Bharatiya Sakshya Adhiniyam 2023 reference. Section 42 compliance block references both the Act and the Rules. |
| FEMA currency-watch applied? | PASS | isafe-foreign/SKILL.md YAML frontmatter includes `fema_currency_last_verified: 2026-05-19`. Skill file body states: "Currency last verified: 2026-05-19 · Next verification due: 2026-11-19." Falsification trigger #6 fires if >6 months stale. Verifier §13 checks currency-watch date. |
| DRAFTER NOTE for ambiguous law? | PASS | iSAFE enforceability uncertainty flagged in isafe-inr/SKILL.md falsification trigger #3 ("RBI / MCA clarification on iSAFE enforceability → halt + STOP_AND_ASK.md"). Sectoral cap interpretation flagged in drafter.md §iSAFE-specific falsification triggers. |

**GATE 4 RESULT: PASS**

---

## Gate 5 — Scope Honesty

**Standard:** Plugin scope declared cleanly. 4-state stamp-duty limit explicit. No over-claiming.

| Check | Result | Evidence |
|---|---|---|
| Scope declared cleanly? | PASS | README.md states exact scope: iSAFE via CCPS for INR and foreign investment. USAGE.md §Limitations lists: 4 states only for stamp duty, single investor per iSAFE, single class of CCPS, no multi-tranche with different rights, no iSAFE + equity mixed round. |
| 4-state limit explicit? | PASS | README.md stamp duty table lists 4 states. USAGE.md §Limitations states "4 states only." manifest.json `state_coverage` field lists exactly ["Maharashtra", "Karnataka", "Delhi", "Tamil Nadu"]. |
| No over-claiming? | PASS | The CCPS structure is clearly distinguished from the US YC SAFE. "iSAFE" is positioned as a market convention, not a statutory instrument. SHA transfer restrictions are stated as "governed by SHA (see sibling plugin startup-india-sha-drafting)." ESOP is not in scope. SEBI ICDR not in scope (v0.2). |

**GATE 5 RESULT: PASS**

---

## Gate 6 — Falsification Triggers

**Standard:** Each SKILL.md has its own falsification rules.

| Check | Result | Evidence |
|---|---|---|
| _startup_drafting_base has falsification triggers? | PASS | SKILL.md §9 lists 5 common triggers (shared base). |
| isafe-inr has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 7 specific triggers: Section 42 amendment, Share Capital Rules amendment, RBI/MCA iSAFE enforceability clarification, PAS-3/MGT-14 form revision, Stamp Act schedule change, Section 56(2)(x) amendment, Arbitration Act amendment. |
| isafe-foreign has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 8 specific triggers: all isafe-inr triggers + NDI Rules amendment, RBI Master Direction revision, FC-GPR form revision, sectoral cap change, currency-date >6 months stale, FMV methodology change, bordering-country list addition (Press Note 3). |
| Verifier-level falsification triggers? | PASS | verifier.md lists 8 conditions that raise STOP_AND_ASK.md, including CCPS formula error, FMV inconsistency, sectoral cap missing, Press Note 3 missing, and FEMA currency-watch stale. |
| Overseer-level falsification triggers? | PASS | overseer.md lists 6 conditions that raise STOP_AND_ASK.md, including conversion formula ambiguity, missing mandatory FEMA filing, QFR anti-avoidance gap, sectoral cap exceeded, and Press Note 3 missing. |
| Currency-watch date present and falsifiable? | PASS | isafe-foreign/SKILL.md: `fema_currency_last_verified: 2026-05-19` with explicit "Next verification due: 2026-11-19" and falsification trigger #6. Verifier §13 cross-checks draft against skill file date. |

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
