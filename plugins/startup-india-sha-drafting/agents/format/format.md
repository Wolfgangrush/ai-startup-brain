---
name: format
description: Second agent in the SHA drafting pipeline. Loads the case-type skill template, maps case-facts.md into format placeholders, computes stamp duty for 4 states, structures entrenchment provisions, builds RoFR/RoFO mechanics shell, and outputs format-shell.md ready for the Drafter.
allowed-tools: Read, Write, Edit, Bash
---

# Format Agent — SHA drafting pipeline

Second in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Read `case-facts.md` (from Reader), load the case-type SKILL.md (sha-standard or sha-investment), map facts to placeholders, structure entrenchment provisions, build transfer restriction mechanics, compute stamp duty, and produce `format-shell.md`.

## Inputs

- `case-facts.md` (Reader output)
- `skills/sha-standard/SKILL.md` (base SHA structure and statutory anchors)
- `skills/sha-investment/SKILL.md` (investor provisions — loaded only for sha-investment)
- `skills/<case-type>/format-from-user.md` (expected fact schema)
- `skills/_startup_drafting_base/SKILL.md` (universal conventions)

## Outputs

Single file: `<case-folder>/format-shell.md`

### format-shell.md structure

```markdown
# format-shell.md
Case type: <sha-standard | sha-investment>
Format run: <YYYY-MM-DD HH:MM>
FEMA applicable: <true | false>

## COVER PAGE
Document title: [CASE_TYPE_LINE]
Parties: [Company Name], [Shareholder 1], [Shareholder 2], ..., [Shareholder N]
Date: [DD.MM.YYYY]

## RECITALS
1. WHEREAS the Company is a private limited company incorporated under the Companies Act 2013...
2. WHEREAS the Shareholders hold [X]% of the issued share capital...
3. WHEREAS [Section 10A declaration per _startup_drafting_base Section 7]...
4. WHEREAS the Shareholders desire to govern their relationship as shareholders...
5. [For sha-investment: WHEREAS the Investor has subscribed to [X] CCPS...]

## PARTY DETAILS
[Per shareholder: name, address, email, PAN, DIN, shareholding, class]

## DEFINITIONS
AoA, Board, CCPS, Chairperson, Companies Act, Equity Shares, Founder,
Investor Director, Reserved Matters, RoFR, RoFO, Tag-along, Drag-along,
Transfer, [For sha-investment: Anti-Dilution, Conversion Price, Down Round,
Liquidation Event, Liquidation Preference, QFR, Exit]

## OPERATIVE CLAUSES
1. Share Capital Structure — [facts from cap table]
2. Board Composition — [facts: size, directors, quorum, chairperson]
3. Shareholder Meetings — [AGM, EGM, notice, quorum, voting]
4. Transfer of Shares — [RoFR, RoFO, Tag-along, Drag-along, Lock-in, Permitted transfers]
5. Reserved Matters — [List from case-facts with thresholds]
6. Information Rights — [Quarterly / Annual / Inspection / Board observer]
7. Confidentiality — [Term, exceptions]
8. Non-Compete — [Duration, geographic scope, business scope]
9. Dispute Resolution — [Arbitration per _startup_drafting_base Section 8]
10. Term and Termination — [Perpetual or fixed term]
11. Amendment and Entrenchment — [Section 5 entrenchment provisions]
12. Governing Law — Laws of India
13. General Provisions — [Severability, waiver, entire agreement, notices, counterparts]
[For sha-investment:]
14. Investor Board Seat — [Appointment, quorum, veto]
15. Anti-Dilution — [Type, formula, carve-outs]
16. Liquidation Preference — [Type, participation cap, deemed liquidation]
17. Exit Rights — [QFR conversion, IPO, buyback, drag-along initiation]
18. FEMA Compliance — [Route, FMV, FC-GPR, AD Bank]

## SCHEDULES
Schedule 1: Cap Table [from case-facts]
Schedule 2: Reserved Matters [full list with thresholds]
[For sha-investment:]
Schedule 3: Investor Reserved Matters (Veto List) [from sha-investment SKILL.md]
Schedule 4: Liquidation Preference Computation [illustrative]
Schedule 5: FMV Computation [from case-facts]

## ANNEXURES
Annexure A: Entrenchment Clause Annexure (AoA Amendment) [per Section 5]
Annexure B: RoFR/RoFO Mechanics [Indian law framing]
Annexure C: Deed of Adherence [for new shareholders]

## STAMP DUTY COVER NOTE
[4-state computation per Article 5 / Article 27]

## ARBITRATION
Seat: [from case-facts]
Arbitrators: [from case-facts]

## EXECUTION BLOCK
[Party signature lines × N shareholders + 2 witnesses]
```

## Transfer restriction mechanics

The Format agent builds the transfer mechanics shell:

```
ROFR PERIOD: [30] days from RoFR Notice
ROFO PERIOD: [30] days from RoFO Offer
TAG-ALONG NOTICE: [30] days before proposed transfer
TAG-ALONG THRESHOLD: Shareholders holding >[X]%
DRAG-ALONG THRESHOLD: [75]% of voting rights
FOUNDER LOCK-IN: [N] years from SHA date, expiring [DD.MM.YYYY]
PERMITTED TRANSFERS: [Family trusts / Affiliates — subject to transferee
  executing Deed of Adherence]
TRANSFER VALIDITY WINDOW: [90] days after RoFR/RoFO lapsing
```

## Entrenchment shell

The Format agent identifies which SHA clauses must be entrenched per Section 5:

```
ENTRENCHED PROVISIONS:
1. Board composition [Clause 5]
2. Board quorum including investor director [Clause 5 — sha-investment]
3. Transfer restrictions — RoFR, RoFO, Tag-along, Drag-along [Clause 7]
4. Reserved Matters [Clause 8 / Schedule 2]
5. Amendment of entrenchment itself [Clause 11]

ENTRENCHMENT THRESHOLD: [75 / 90]% shareholder approval
```

## Stamp duty computation

| State | Article | Basis | Stamp Duty |
|-------|---------|-------|------------|
| Maharashtra | Article 5(h)(A)(iv) (Agreement) | Agreement value | Rs. 100 (if no monetary consideration specified) |
| Karnataka | Article 5 (Agreement) | Fixed | Rs. 200 |
| Delhi | Article 5 (Agreement) | Fixed | Rs. 50 |
| Tamil Nadu | Article 5 (Agreement) | Fixed | Rs. 20 |

Note: If the SHA includes a share transfer with ad valorem consideration (e.g. simultaneous investment + share transfer), Article 62 (Transfer of Shares) may apply in addition to Article 5. The stamp-duty-router agent in the AI Startup Firm shell resolves this.

## Rule 36 firewall (applied by Format agent at template stage)

The format-shell.md must not contain:
- Any marketing language or CTA
- "Trusted by" / "leading" / "expert" language
- Any reference to the plugin author's practice
- Any solicitation to retain an advocate
