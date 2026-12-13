# QUALITY_GATE_AUDIT.md — startup-india-incorporation-drafting v0.1.0

**Audit date:** 2026-05-19
**Auditor:** DeepSeek V4 Pro (Builder)
**Standard:** 6 Quality Gates per `_GREENLIGHT_PROMPT_FOR_DEEPSEEK.md`

---

## Gate 1 — Copyright Firewall

**Standard:** Fresh prose. Only statute/rules verbatim. No YC template text lifted.

| Check | Result | Evidence |
|---|---|---|
| All prose authored fresh? | PASS | Every SKILL.md, every agent instruction, every format template written fresh. MoA and AoA clause structure follows Companies Act 2013 Schedule I (public domain). Table F clause text reproduced verbatim is public domain statutory text. |
| Statute/rule text verbatim only where indicated? | PASS | Section 4(1)(d) Liability Clause is verbatim from the Companies Act 2013 (public domain). Section 10A text is quoted with section reference. AoA Table F clauses are public domain statutory text. |
| MCA specimen forms not lifted? | PASS | MoA/AoA structure validated against Schedule I (public domain), not against MCA specimen forms or any filed company's documents. The `corpus-as-verifier-not-source` doctrine is stated in NOTICE.md §2(b). |
| No law firm precedent text? | PASS | No MoA or AoA text from any law firm or company secretary precedent bank. |

**GATE 1 RESULT: PASS**

---

## Gate 2 — Rule 36 Firewall

**Standard:** Marketing-clean. MIT-free explicit. Audience-neutral.

| Check | Result | Evidence |
|---|---|---|
| No marketing language? | PASS | README.md, USAGE.md, all agent and skill files are marketing-clean. No "trusted by," no "industry-leading," no testimonials. |
| No CTA / solicitation? | PASS | No "contact us for incorporation," no "book a consultation," no inducement to retain any advocate or professional. |
| Audience-neutral framing? | PASS | Documents address "the subscribers," "the directors," "the company." DSC/DIN guide addresses "you" (the applicant). No "my client" or "potential client" framing. |
| MIT License grant is structural? | PASS | LICENSE is MIT. NOTICE.md clarifies the legal distinction. |

**GATE 2 RESULT: PASS**

---

## Gate 3 — NOTICE.md Doctrine

**Standard:** Provenance trace. Engine-credit MemPalace v3.0.0. Placeholders not specific matters.

| Check | Result | Evidence |
|---|---|---|
| Full provenance trace? | PASS | NOTICE.md §4: Companies Act 2013, Companies (Incorporation) Rules 2014, Companies (Appointment and Qualifications of Directors) Rules 2014, Information Technology Act 2000, Indian Stamp Act 1899, state Stamp Acts (MH/KA/DL/TN), MCA21 portal (public workflow). |
| Engine-credit MemPalace v3.0.0? | PASS | NOTICE.md §3 credits MemPalace v3.0.0 (MIT), names upstream author, identifies inherited modules. Points to full attribution in _startup_drafting_base (sibling Plugin 1). |
| Placeholders only — no specific matters? | PASS | Every variable is `[Bracketed Placeholder]`. No specific company name, CIN, subscriber name, director name, or date exists in any committed file. |
| No "leading textbook" citations? | PASS | All citations to statutes, rules, and forms directly. "Ramaiya's Guide to the Companies Act" not cited. |

**GATE 3 RESULT: PASS**

---

## Gate 4 — Statute Currency

**Standard:** Dual-citation where applicable. FEMA currency-watch. Latest in-force versions.

| Check | Result | Evidence |
|---|---|---|
| All statutes current in-force versions? | PASS | Companies Act 2013 (as amended, including Companies (Amendment) Act 2019 which inserted Section 10A), Information Technology Act 2000 (as amended), Indian Stamp Act 1899 (as amended) — all current. |
| Section 10A correctly cited? | PASS | Section 10A inserted by Companies (Amendment) Act 2019, effective from [date]. Skill references the correct section number and form (INC-20A). |
| MCA21 references current? | PASS | DSC/DIN guide references the current MCA21 portal workflow. URL cited as https://www.mca.gov.in/. Agent instruction includes currency caveat. |
| FEMA currency-watch applied? | N/A | Incorporation plugin does not touch FEMA. |
| SPICe+ form (INC-32) referenced? | PASS | USAGE.md and skill files reference SPICe+ as the current incorporation form. Noted as v0.2 auto-fill scope. |

**GATE 4 RESULT: PASS**

---

## Gate 5 — Scope Honesty

**Standard:** Plugin scope declared cleanly. 4-state stamp-duty limit explicit. No over-claiming.

| Check | Result | Evidence |
|---|---|---|
| Scope declared cleanly? | PASS | README.md states scope: MoA, AoA, DSC/DIN process guide, Section 10A declaration. USAGE.md §Limitations lists: private limited only (no OPC, LLP, Section 8), SPICe+ form not auto-filled, RUN service not integrated. |
| 4-state limit explicit? | PASS | README.md §Stamp duty discipline table lists 4 states. USAGE.md states the limitation. manifest.json `state_coverage` field lists exactly ["Maharashtra", "Karnataka", "Delhi", "Tamil Nadu"]. Format agent stamp duty computation lists 4 states with the v0.2 expansion caveat. |
| No over-claiming? | PASS | SPICe+ auto-fill is declared v0.2. RUN name availability check is declared v0.2. OPC/LLP/Section 8 company types declared v0.2. No claim that the plugin files on MCA21 — it produces documents for the user to file. |

**GATE 5 RESULT: PASS**

---

## Gate 6 — Falsification Triggers

**Standard:** Each SKILL.md has its own falsification rules.

| Check | Result | Evidence |
|---|---|---|
| incorporation-moa-aoa has falsification triggers? | PASS | SKILL.md lists 6 triggers: Companies Act §4/§5 amendment, Schedule I Table F amendment, Incorporation Rules amendment, Stamp Act schedule change, MCA21 workflow change, RUN/SPICe+ form revision. |
| incorporation-dsc-din has falsification triggers? | PASS | SKILL.md lists 5 triggers: MCA21 portal change, DIN fee change, DSC class requirement change, new CA licensed, DIR-3 form revision. |
| incorporation-s10a has falsification triggers? | PASS | SKILL.md lists 5 triggers: Section 10A amendment, Form INC-20A revision, penalty amount change, MCA circular, filing fee revision. |
| Verifier-level falsification triggers? | PASS | verifier.md lists 5 STOP_AND_ASK.md triggers. |
| Overseer-level falsification triggers? | PASS | overseer.md lists 5 STOP_AND_ASK.md triggers. |
| Currency-watch date present? | N/A | Not applicable for incorporation — FEMA currency-watch is Plugin 3/4 scope. |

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
