# QUALITY_GATE_AUDIT.md — startup-india-founders-agreement-drafting v0.1.0

**Audit date:** 2026-05-19
**Auditor:** DeepSeek V4 Pro (Builder)
**Standard:** 6 Quality Gates per `_GREENLIGHT_PROMPT_FOR_DEEPSEEK.md`

---

## Gate 1 — Copyright Firewall

**Standard:** Fresh prose. Only statute/rules verbatim. No YC template text lifted.

| Check | Result | Evidence |
|---|---|---|
| All prose authored fresh? | PASS | Every SKILL.md clause structure, every agent instruction, and every format template was written fresh for this plugin. No YC template text was copied. |
| Statute/rule text verbatim only where indicated? | PASS | Statutory recitations are enclosed in quotation marks with section reference end-notes per _startup_drafting_base Section 4 rule 5. Example: Arbitration clause in SKILL.md §8 quotes specific Act provisions with section attribution. |
| YC templates used as verifier only? | PASS | YC SAFE, founder agreement templates referenced for clause *selection* (which clauses are conventional) but never for clause *language* (how to phrase them). NOTICE.md §2(b) explicitly states this doctrine. |
| No law firm precedent text? | PASS | No prose from any Indian law firm, legal publisher, or commercially compiled corpus is present. |

**GATE 1 RESULT: PASS**

---

## Gate 2 — Rule 36 Firewall

**Standard:** Marketing-clean. MIT-free explicit. Audience-neutral.

| Check | Result | Evidence |
|---|---|---|
| No marketing language? | PASS | README.md, USAGE.md, agent files, and skill files contain no "trusted by," "industry-leading," "expert," testimonials, or promotional language. |
| No CTA / solicitation? | PASS | No "contact us," "book a consultation," "retain our services," or any inducement to retain any advocate. README.md Disclaimer section explicitly states no commercial engagement is offered. |
| Audience-neutral framing? | PASS | All documents address "founders," "the parties," "the company." No "my client," "potential clients," or audience presupposing solicitor-client relationship. |
| MIT License grant is structural only? | PASS | LICENSE is equivalent to MIT template. NOTICE.md §5 clarifies the legal distinction between license grant and advocate-client relationship. |

**GATE 2 RESULT: PASS**

---

## Gate 3 — NOTICE.md Doctrine

**Standard:** Provenance trace. Engine-credit MemPalace v3.0.0. Placeholders not specific matters.

| Check | Result | Evidence |
|---|---|---|
| Full provenance trace? | PASS | NOTICE.md §4 lists every public-domain statute that the plugin's content traces to: Indian Contract Act 1872, Companies Act 2013, Specific Relief Act 1963, Arbitration and Conciliation Act 1996, Copyright Act 1957, Income Tax Act 1961, Indian Stamp Act 1899, state Stamp Acts (MH/KA/DL/TN). |
| Engine-credit MemPalace v3.0.0? | PASS | NOTICE.md §3 explicitly credits MemPalace v3.0.0 (MIT), names the upstream author (Milla Jovovich / mempalace contributors), and identifies the modules the AI Startup Firm shell inherits. README.md license section also credits the engine. |
| Placeholders only — no specific matters? | PASS | Every variable in every skill and format file is `[Bracketed Placeholder]`. No specific person's name, company, date, or identifying information exists in any committed file. Verified across all 14 files. |
| No "leading textbook" citations? | PASS | All citations are to statutes, rules, or forms directly. No "V. Sudhish Pai says," no textbook-as-authority. |

**GATE 3 RESULT: PASS**

---

## Gate 4 — Statute Currency

**Standard:** Dual-citation where applicable. FEMA currency-watch. Latest in-force versions.

| Check | Result | Evidence |
|---|---|---|
| All statutes are current in-force versions? | PASS | Companies Act 2013 (as amended), Arbitration and Conciliation Act 1996 (as amended 2015, 2019, 2021), Income Tax Act 1961 (as amended), Copyright Act 1957 (as amended 2012), Indian Stamp Act 1899 (as amended) — all verified as current. |
| Dual-citation where applicable? | PASS | NOTICE.md §5: Bharatiya Sakshya Adhiniyam 2023 cited with corresponding Indian Evidence Act 1872 section reference (Section 132 / Section 126). |
| FEMA currency-watch applied? | N/A | Plugin 1 (Founders' Agreement) does not touch FEMA rules. No foreign investment in scope. Currency-watch applies to Plugin 3 (iSAFE) and Plugin 4 (SHA). |
| DRAFTER NOTE for ambiguous law? | PASS | Non-compete Section 27 reasonableness test includes Drafter flag mechanism for clauses that may be unenforceable (SKILL.md §Non-compete, reader.md stop condition 8). |

**GATE 4 RESULT: PASS** (FEMA currency-watch is N/A for this plugin)

---

## Gate 5 — Scope Honesty

**Standard:** Plugin scope declared cleanly. 4-state stamp-duty limit explicit. No over-claiming.

| Check | Result | Evidence |
|---|---|---|
| Scope declared cleanly? | PASS | README.md §1 states exact scope: Founders' Agreement with 2-4 co-founders + Co-founder Exit + Vesting. USAGE.md §Limitations lists: max 4 founders, private limited only, English only, no foreign-founder FEMA overlay. |
| 4-state limit explicit? | PASS | README.md §Stamp duty discipline table lists 4 states with exact Article and duty. USAGE.md §Stamp duty states the limitation. manifest.json `state_coverage` field lists exactly ["Maharashtra", "Karnataka", "Delhi", "Tamil Nadu"]. Every stamp duty reference in the skills includes the v0.1 / v0.2 boundary statement. |
| No over-claiming? | PASS | ESOP is handled only via Section 56 sweat equity + vesting. Full ESOP plan with Rule 12 is declared as v0.2 scope. NDA is an auxiliary output, not a standalone case type. SHA is explicitly stated as "covered by sibling plugin startup-india-sha-drafting." |

**GATE 5 RESULT: PASS**

---

## Gate 6 — Falsification Triggers

**Standard:** Each SKILL.md has its own falsification rules.

| Check | Result | Evidence |
|---|---|---|
| _startup_drafting_base has falsification triggers? | PASS | SKILL.md §9 lists 5 common triggers: Stamp Act schedule change, Arbitration Act amendment, Companies Act amendment, Income Tax Act amendment, BCI Rule 36 amendment. |
| founder-agreement-standard has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 6 specific triggers: Arbitration Act amendment, Copyright Act §19 amendment, Section 27 judicial interpretation shift, Stamp Act schedule change, Section 10A amendment, Section 56 Rules amendment. |
| founder-exit-vesting has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 6 specific triggers: Section 56 amendment, Rule 8(5) lock-in period change, Section 17(2)(vi) amendment, Section 56(2)(x) FMV change, Stamp Act schedule change, Arbitration Act amendment. |
| Verifier-level falsification triggers? | PASS | verifier.md §Falsification triggers lists 5 conditions that raise STOP_AND_ASK.md. |
| Overseer-level falsification triggers? | PASS | overseer.md §Overseer falsification triggers lists 4 conditions that raise STOP_AND_ASK.md. |
| Currency-watch date present? | N/A | This plugin does not touch FEMA. Currency-watch applies to Plugin 3 and 4. |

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
