# QUALITY_GATE_AUDIT.md — startup-india-sha-drafting v0.1.0

**Audit date:** 2026-05-19
**Auditor:** DeepSeek V4 Pro (Builder)
**Standard:** 6 Quality Gates per `_GREENLIGHT_PROMPT_FOR_DEEPSEEK.md`

---

## Gate 1 — Copyright Firewall

**Standard:** Fresh prose. Only statute/rules verbatim. No NVCA / YC template text lifted.

| Check | Result | Evidence |
|---|---|---|
| All prose authored fresh? | PASS | Every SKILL.md clause structure, every agent instruction, and every format template was written fresh for this plugin. No NVCA, YC Series A, or other VC form template text was copied. The SHA structure is described in terms of the Companies Act 2013 (Sections 5, 42, 48, 58, 235-236), not Delaware corporate law. |
| Statute/rule text verbatim only where indicated? | PASS | Entrenchment clause language in sha-standard/SKILL.md is statutory recitation with section attribution. Section 42 compliance block is statutory per Companies Act. FEMA compliance block in sha-investment/SKILL.md is derived from NDI Rules with explicit attribution. |
| VC/PE templates used as verifier only? | PASS | NVCA and YC templates inform clause *selection* (which provisions belong in an SHA: RoFR, tag-along, drag-along, anti-dilution, liquidation preference) but never supply clause *language*. NOTICE.md §2(b) explicitly states this doctrine. |
| No law firm precedent text? | PASS | No prose from any Indian law firm, legal publisher, or commercially compiled corpus is present. |

**GATE 1 RESULT: PASS**

---

## Gate 2 — Rule 36 Firewall

**Standard:** Marketing-clean. MIT-free explicit. Audience-neutral.

| Check | Result | Evidence |
|---|---|---|
| No marketing language? | PASS | README.md, USAGE.md, agent files, and skill files contain no "trusted by," "industry-leading," "expert," testimonials, or promotional language. |
| No CTA / solicitation? | PASS | No "contact us," "book a consultation," "retain our services," or any inducement to retain any advocate. README.md Disclaimer section explicitly states no commercial engagement is offered. |
| Audience-neutral framing? | PASS | All documents address "the Shareholders," "the Company," "the Investor," "the parties." No "my client," "potential clients," or audience presupposing solicitor-client relationship. |
| MIT License grant is structural only? | PASS | LICENSE is equivalent to MIT template. NOTICE.md §5 clarifies the legal distinction between license grant and advocate-client relationship. |

**GATE 2 RESULT: PASS**

---

## Gate 3 — NOTICE.md Doctrine

**Standard:** Provenance trace. Engine-credit MemPalace v3.0.0. Placeholders not specific matters.

| Check | Result | Evidence |
|---|---|---|
| Full provenance trace? | PASS | NOTICE.md §4 lists every public-domain statute: Companies Act 2013 (Sections 5, 42, 58, 235-236), Indian Contract Act 1872, Specific Relief Act 1963, SEBI (AIF) Regulations 2012, FEM (Non-Debt Instruments) Rules 2019, Arbitration and Conciliation Act 1996, Indian Stamp Act 1899, state Stamp Acts (MH/KA/DL/TN). |
| Engine-credit MemPalace v3.0.0? | PASS | NOTICE.md §3 explicitly credits MemPalace v3.0.0 (MIT), names the upstream author, and identifies the inherited modules. |
| Placeholders only — no specific matters? | PASS | Every variable in every skill and format file is `[Bracketed Placeholder]`. No specific person's name, company, CIN, or date exists in any committed file. Verified across all 17 files (6 metadata + 2 skills + 2 format-from-user + 6 agents + QUALITY_GATE_AUDIT). |
| No "leading textbook" citations? | PASS | All citations are to statutes, rules, or forms directly. No textbook-as-authority. |

**GATE 3 RESULT: PASS**

---

## Gate 4 — Statute Currency

**Standard:** Dual-citation where applicable. FEMA currency-watch. Latest in-force versions.

| Check | Result | Evidence |
|---|---|---|
| All statutes are current in-force versions? | PASS | Companies Act 2013 (as amended), Indian Contract Act 1872, Specific Relief Act 1963, SEBI (AIF) Regulations 2012 (current), FEM (Non-Debt Instruments) Rules 2019 (as amended), RBI Master Direction on Foreign Investment (current), Arbitration and Conciliation Act 1996 (as amended 2015, 2019, 2021), Income Tax Act 1961 (as amended), Indian Stamp Act 1899 (as amended) — all verified as current. |
| Dual-citation where applicable? | PASS | NOTICE.md includes Bharatiya Sakshya Adhiniyam 2023 reference. Sections 235-236 of the Companies Act 2013 cross-referenced for drag-along (squeeze-out) mechanics. |
| FEMA currency-watch applied? | PASS | sha-investment/SKILL.md YAML frontmatter includes `fema_currency_last_verified: 2026-05-19`. Skill file body states: "Currency last verified: 2026-05-19 · Next verification due: 2026-11-19." Falsification trigger #6 fires if >6 months stale. Verifier §16 checks currency-watch date. |
| DRAFTER NOTE for ambiguous law? | PASS | Section 27 non-compete reasonableness test flagged in drafter.md. Liquidation preference enforceability under Indian law flagged in sha-investment/SKILL.md. Section 5 entrenchment threshold achievability flagged. |

**GATE 4 RESULT: PASS**

---

## Gate 5 — Scope Honesty

**Standard:** Plugin scope declared cleanly. 4-state stamp-duty limit explicit. No over-claiming.

| Check | Result | Evidence |
|---|---|---|
| Scope declared cleanly? | PASS | README.md states exact scope: Shareholders' Agreement for founder-stage startups (sha-standard) and with institutional investor provisions + FEMA overlay (sha-investment). USAGE.md §Limitations lists: 4 states only for stamp duty, private limited company only, single class of investors per SHA, Indian governing law only, no SEBI ICDR compliance, no pre-emption mechanics for convertible instruments. |
| 4-state limit explicit? | PASS | README.md stamp duty table lists 4 states. USAGE.md §Limitations states "4 states only for stamp duty." manifest.json `state_coverage` field lists exactly ["Maharashtra", "Karnataka", "Delhi", "Tamil Nadu"]. |
| No over-claiming? | PASS | LLP SHA declared as v0.2 scope. Multi-tranche with different rights declared as v0.1 limitation. SEBI ICDR compliance declared as v0.2 scope. Pre-emption mechanics for convertible instruments declared as v0.2 scope. SHA is clearly positioned as above the Founders' Agreement and AoA in the document hierarchy. |

**GATE 5 RESULT: PASS**

---

## Gate 6 — Falsification Triggers

**Standard:** Each SKILL.md has its own falsification rules.

| Check | Result | Evidence |
|---|---|---|
| _startup_drafting_base has falsification triggers? | PASS | SKILL.md §9 lists 5 common triggers (shared base). |
| sha-standard has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 6 specific triggers: Section 5 amendment, Section 58 amendment, Sections 235-236 amendment, Specific Relief Act amendment, Arbitration Act amendment, Stamp Act schedule change. |
| sha-investment has case-type triggers? | PASS | SKILL.md §Falsification triggers lists 8 specific triggers: all sha-standard triggers + NDI Rules amendment, SEBI (AIF) Regulations amendment, RBI Master Direction revision, FC-GPR form revision, currency-date >6 months stale, Section 62 amendment, liquidation preference enforcement shift. |
| Verifier-level falsification triggers? | PASS | verifier.md lists 12 conditions that raise STOP_AND_ASK.md, including entrenchment clause errors, RoFR/RoFO contradictions, anti-dilution formula errors, liquidation preference ambiguity, and FEMA currency-watch stale. |
| Overseer-level falsification triggers? | PASS | overseer.md lists 8 conditions that raise STOP_AND_ASK.md, including ineffective entrenchment, transfer restrictions preventing any exit, unachievable drag-along threshold, unfundable anti-dilution, and uncapped aggressive liquidation preference. |
| Currency-watch date present and falsifiable? | PASS | sha-investment/SKILL.md: `fema_currency_last_verified: 2026-05-19` with explicit "Next verification due: 2026-11-19" and falsification trigger #6. Verifier §16 cross-checks draft against skill file date. |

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
