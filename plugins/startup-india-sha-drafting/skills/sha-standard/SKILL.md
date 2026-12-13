---
name: sha-standard
description: Draft a Shareholders' Agreement for an Indian private limited company with founders and early shareholders. Companies Act 2013 Sections 5 (Entrenchment), 42 (Private Placement), 58 (Rectification of Register), 235-236 (Drag-along). Indian RoFR/RoFO under Indian Contract Act 1872. No institutional investor. No FEMA. Auto-fires on "draft sha" or "shareholders agreement india".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Shareholders' Agreement (Standard) — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md` (shared across all IN-startup plugins)

## Case-type metadata

```yaml
case_type_line: SHAREHOLDERS' AGREEMENT
case_short_code: SHA-STANDARD
document_type: Shareholders' Agreement
statutory_anchors:
  - Companies Act 2013 (Section 5 — Entrenchment of Articles)
  - Companies Act 2013 (Section 42 — Private Placement)
  - Companies Act 2013 (Section 58 — Rectification of Register of Members)
  - Companies Act 2013 (Sections 235-236 — Acquisition / Drag-along)
  - Companies Act 2013 (Section 48 — Variation of Class Rights)
  - Indian Contract Act 1872
  - Specific Relief Act 1963
  - Arbitration and Conciliation Act 1996
  - Indian Stamp Act 1899
investor_type: None (founders and early shareholders only)
fema_applicable: false
```

## SHA structure

The Shareholders' Agreement is structured with the following sections:

1. **Cover Page** — Document title, parties, date, CIN, registered office state
2. **Recitals** — Background of the Company, the Shareholders, the Agreement
3. **Definitions** — AoA, Board, CCPS, Chairperson, Companies Act, Equity Shares, Founder, Investor Director, Reserved Matters, RoFR, RoFO, Tag-along, Drag-along, Transfer
4. **Share Capital Structure** — Authorised, issued, subscribed, paid-up capital. Cap table as Schedule 1.
5. **Board Composition** — Board size, founder directors, Chairperson, quorum, meeting frequency, circular resolutions
6. **Shareholder Meetings** — AGM, EGM, notice, quorum, voting rights (one vote per equity share)
7. **Transfer of Shares** — RoFR (Right of First Refusal), RoFO (Right of First Offer), Tag-along rights, Drag-along rights, Permitted transfers (to family trusts, affiliates), Lock-in periods
8. **Reserved Matters** — Actions requiring special majority / unanimous shareholder approval
9. **Information Rights** — Financial statements, audit reports, inspection of registers
10. **Confidentiality** — Non-disclosure of company information, term, exceptions
11. **Non-Compete** — Founders not to compete during SHA term (Section 27 reasonableness test)
12. **Dispute Resolution** — Arbitration per Arbitration Act 1996, seat per case-facts
13. **Term and Termination** — Perpetual unless terminated by written agreement or on dissolution of Company
14. **Amendment** — In writing, signed by all parties. Entrenchment per Section 5.
15. **Governing Law** — Laws of India
16. **General Provisions** — Severability, waiver, entire agreement, notices, counterparts
17. **Execution** — Parties, witnesses

## Entrenchment (Section 5 Companies Act 2013)

Section 5 of the Companies Act 2013 allows the AoA to contain "entrenched provisions" — provisions that can only be amended by a higher threshold than a special resolution. The SHA includes:

1. A covenant that the AoA will be amended to entrench specified provisions (typically: Board composition, Transfer restrictions, Reserved matters)
2. A covenant that the parties will vote their shares to maintain the entrenchment
3. An Entrenchment Clause Annexure with the text of the proposed AoA amendment

The Drafter generates:
```
## ENTRENCHMENT OF ARTICLES (SECTION 5)

1. The Parties agree that the following provisions of this Agreement shall
   be entrenched in the Articles of Association of the Company pursuant to
   Section 5 of the Companies Act 2013:
   (a) Board composition and appointment rights [Clause 5]
   (b) Transfer restrictions [Clause 7]
   (c) Reserved Matters [Clause 8]

2. The Parties shall, within [30] days of this Agreement, cause the
   Company to amend its Articles of Association to include the entrenchment
   provisions set out in Annexure [X] (Entrenchment Clause Annexure).

3. The Parties agree that the entrenched provisions shall not be amended,
   varied, or rescinded except with the approval of shareholders holding
   not less than [75 / 90]% of the voting rights of the Company, in
   addition to the requirements of any other resolution required under the
   Companies Act 2013.

4. Each Party undertakes to exercise all voting rights attached to its
   Shares to give effect to the entrenchment and to oppose any resolution
   that would amend, vary, or rescind an entrenched provision without the
   required majority.

5. The Company shall file Form MGT-14 with the Registrar of Companies
   within 30 days of the amendment to the Articles of Association giving
   effect to the entrenchment.
```

## Indian RoFR / RoFO (Indian Contract Act framing)

The RoFR/RoFO provisions are drafted under the Indian Contract Act 1872 (not Delaware law):

### Right of First Refusal (RoFR)

```
## RIGHT OF FIRST REFUSAL (ROFR)

1. A Transferring Shareholder who receives a bona fide third-party offer
   for its Shares ("Third-Party Offer") shall give notice to the Company
   and the Continuing Shareholders ("RoFR Notice").

2. The RoFR Notice shall contain:
   (a) The number and class of Shares proposed to be transferred
   (b) The identity of the proposed transferee
   (c) The price per Share and payment terms
   (d) A copy of the Third-Party Offer

3. The Continuing Shareholders may, within [30] days of the RoFR Notice,
   elect to purchase their pro-rata portion of the Offered Shares at the
   Third-Party Offer price.

4. Pro-rata share = (Shares held by Continuing Shareholder) / (Total Shares
   held by all Continuing Shareholders).

5. If any Continuing Shareholder does not elect in full, the electing
   shareholders may purchase the unsubscribed portion pro-rata.

6. If the Continuing Shareholders do not elect to purchase all Offered
   Shares within the RoFR Period, the Transferring Shareholder may transfer
   the unsubscribed Shares to the Third-Party Purchaser on terms no more
   favourable than the Third-Party Offer, within [90] days.
```

### Right of First Offer (RoFO)

Where specified, the RoFO gives existing shareholders the right to purchase before the shares are offered to third parties:

```
## RIGHT OF FIRST OFFER (ROFO)

1. A Transferring Shareholder desiring to transfer Shares shall first offer
   such Shares to the Continuing Shareholders at a price and on terms
   determined by the Transferring Shareholder ("RoFO Offer").

2. The Continuing Shareholders may accept the RoFO Offer within [30] days.

3. If the Continuing Shareholders do not accept the RoFO Offer in full,
   the Transferring Shareholder may transfer the Shares to any third party
   at a price not less than the RoFO Offer price, within [90] days.
```

## Tag-along / Drag-along (Sections 235-236 cross-ref)

### Tag-along

```
## TAG-ALONG RIGHTS

1. If a Majority Shareholder proposes to transfer Shares constituting more
   than [50]% of the voting rights to a Third-Party Purchaser, the Minority
   Shareholders may tag along on a pro-rata basis.

2. The Majority Shareholder shall give a Tag-Along Notice to all Minority
   Shareholders at least [30] days before the proposed transfer.

3. Each Minority Shareholder may elect to sell up to its pro-rata share of
   the Shares being sold to the Third-Party Purchaser at the same price
   and on the same terms as the Majority Shareholder.

4. Pro-rata share of a Minority Shareholder = (Shares held by the Minority
   Shareholder) / (Total Shares held by all Shareholders) × (Shares being
   sold by the Majority Shareholder).

5. This clause is in addition to and not in derogation of the protections
   available to minority shareholders under Sections 235-236 of the
   Companies Act 2013.
```

### Drag-along

```
## DRAG-ALONG RIGHTS

1. If shareholders holding not less than [75]% of the voting rights
   ("Dragging Shareholders") approve a sale of the Company or all its
   assets to a Third-Party Purchaser ("Drag-Along Sale"), the Dragging
   Shareholders may require all other Shareholders ("Dragged Shareholders")
   to sell their Shares to the Third-Party Purchaser.

2. The Dragged Shareholders shall receive the same price per Share and
   the same terms as the Dragging Shareholders.

3. The Drag-Along Sale must be a bona fide arm's-length transaction.

4. This clause is exercisable only if the Drag-Along Sale is approved by
   the Board and by shareholders holding the Drag-Along Threshold.

5. Drag-along does not apply to Shares that are subject to a statutory
   lock-in that has not expired.
```

---

## Falsification triggers

1. **Companies Act Section 5 amendment** → re-validate entrenchment clause and voting thresholds
2. **Companies Act Section 58 amendment** → re-validate rectification of register provision
3. **Companies Act Sections 235-236 amendment** → re-validate drag-along / squeeze-out mechanics
4. **Specific Relief Act 1963 amendment** → re-validate enforceability of affirmative covenants
5. **Arbitration Act 1996 amendment** → re-validate Section 12(5) + Schedule VII language
6. **Stamp Act schedule change** in any of 4 states → re-compute (Article 5 / 27)
