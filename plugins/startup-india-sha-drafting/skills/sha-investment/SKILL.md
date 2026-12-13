---
name: sha-investment
description: Draft a Shareholders' Agreement for an Indian private limited company with institutional investor provisions. Extends sha-standard with investor board seat, reserved matters schedule, anti-dilution, liquidation preference, information rights, and exit rights. FEMA overlay for foreign investors. Auto-fires on "draft sha investment" or "shareholders agreement investor india".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Shareholders' Agreement (Investment) — Draft Skill

Extends: `skills/sha-standard/SKILL.md` · `skills/_startup_drafting_base/SKILL.md`

**FEMA currency-watch: Currency last verified 2026-05-19. Verify if >6 months stale.**

## Case-type metadata

```yaml
case_type_line: SHAREHOLDERS' AGREEMENT (INVESTMENT)
case_short_code: SHA-INVESTMENT
document_type: Shareholders' Agreement with Investor Provisions
statutory_anchors:
  - All SHA-STANDARD anchors (Companies Act 2013 Sections 5, 42, 48, 58, 235-236)
  - Companies Act 2013 (Section 62 — Further Issue of Share Capital)
  - Companies Act 2013 (Section 42 — Private Placement, 200-person cap)
  - SEBI (AIF) Regulations 2012 (for AIF investors)
  - FEM (Non-Debt Instruments) Rules 2019 (Rule 21 — for foreign investors)
  - RBI Master Direction on Foreign Investment in India
  - Form FC-GPR (FIRMS portal — for foreign investors)
  - Income Tax Act 1961 (Section 56(2)(x) — FMV)
  - Arbitration and Conciliation Act 1996
  - Indian Stamp Act 1899
investor_type: Institutional / Foreign
fema_applicable: true
fema_currency_last_verified: 2026-05-19
```

## Additional sections (beyond sha-standard)

The investment SHA adds these sections to the standard SHA structure:

### Investor Board Seat

```
## INVESTOR DIRECTOR

1. So long as the Investor holds not less than [10]% of the issued share
   capital of the Company (on a fully diluted basis), the Investor shall
   have the right to appoint one (1) director to the Board ("Investor
   Director").

2. The Investor Director may be an employee, partner, or nominee of the
   Investor. The Investor shall notify the Company in writing of the
   appointment, replacement, or removal of the Investor Director.

3. The Investor Director shall be entitled to receive notice of and attend
   all Board meetings and to vote on all matters before the Board.

4. The quorum for any Board meeting shall not be complete without the
   presence of the Investor Director (or their alternate).

5. The Board shall not pass any resolution relating to a Reserved Matter
   (Schedule [X]) without the affirmative vote of the Investor Director.
```

### Reserved Matters Schedule (Investor Veto)

```
## SCHEDULE [X] — RESERVED MATTERS

The Company shall not, without the prior written consent of the Investor
(or the affirmative vote of the Investor Director, as applicable), take
any of the following actions:

A. CONSTITUTIONAL
1. Amend the Memorandum or Articles of Association
2. Change the authorised or paid-up share capital
3. Change the name or registered office of the Company
4. Change the financial year

B. SHARE CAPITAL AND SECURITIES
5. Issue, allot, or create any new shares or securities
6. Sub-divide, consolidate, or vary the rights of any class of shares
7. Issue any employee stock options (ESOP) exceeding [X]% of the issued
   capital
8. Reduce share capital or buy back shares

C. MAJOR TRANSACTIONS
9. Sell, lease, transfer, or dispose of any undertaking or assets exceeding
   Rs. [Amount] or [X]% of the net worth of the Company
10. Create any mortgage, charge, lien, or encumbrance on the Company's
    assets
11. Make any loan, guarantee, or investment exceeding Rs. [Amount]
12. Acquire any company, business, or undertaking

D. BORROWINGS
13. Incur any indebtedness exceeding Rs. [Amount] in aggregate
14. Create any debenture or debt security

E. PERSONNEL
15. Appoint or remove the CEO, Managing Director, or CFO
16. Appoint or remove the statutory auditor
17. Change the remuneration of the CEO or any Whole-Time Director

F. BUSINESS
18. Change the principal business of the Company
19. Enter into any joint venture, partnership, or strategic alliance
20. Commence any new business not ancillary to the existing business

G. RELATED PARTIES
21. Enter into any related party transaction exceeding Rs. [Amount]
22. Amend or waive any term of any agreement with a Related Party

H. DISTRIBUTIONS AND EXIT
23. Declare or pay any dividend
24. Initiate winding up, dissolution, or insolvency proceedings
25. File for an IPO or listing of securities

I. LITIGATION AND IP
26. Settle any litigation or claim exceeding Rs. [Amount]
27. Sell, assign, or exclusively license any material intellectual property
```

### Anti-Dilution

```
## ANTI-DILUTION

1. If the Company issues Equity Shares at a price per share lower than
   the price per share paid by the Investor ("Down Round"), the Investor
   shall be entitled to anti-dilution protection.

2. The anti-dilution adjustment shall be computed on a [Broad-Based
   Weighted Average / Full Ratchet] basis.

3. Broad-Based Weighted Average formula:

   Adjusted Conversion Price = CP × (A + B) / (A + C)

   Where:
   CP  = Existing Conversion Price
   A   = Fully diluted shares before the Down Round
   B   = Shares that would have been issued for the Down Round
         consideration at CP
   C   = Shares actually issued in the Down Round

4. Full Ratchet: The Conversion Price shall be reduced to the Down Round
   price per share.

5. Anti-dilution adjustment does not apply to:
   (a) Shares issued pursuant to an ESOP plan approved by the Board
       (including the Investor Director)
   (b) Shares issued on conversion of the Investor's own CCPS
   (c) Shares issued in a QFR (priced round ≥ Rs. [Threshold])
   (d) Shares issued on a stock split or bonus issue (where all
       shareholders participate pro-rata)

6. The Company shall issue such additional shares to the Investor as are
   necessary to give effect to the anti-dilution adjustment, at no
   additional consideration.
```

### Liquidation Preference

```
## LIQUIDATION PREFERENCE

1. In the event of a Liquidation Event, the Investor shall be entitled to
   receive, before any distribution to the holders of Equity Shares, an
   amount equal to:

   [1x Non-Participating]: The higher of (a) the Investment Amount, or
   (b) the amount the Investor would have received had the CCPS been
   converted into Equity Shares immediately before the Liquidation Event.

   [1x Participating]: The Investment Amount PLUS its pro-rata share
   (on an as-converted basis) of the remaining assets available for
   distribution to Equity Shareholders.

2. The liquidation preference on CCPS is pari passu with any other class
   of preference shares in the capital of the Company.

3. A "Liquidation Event" includes:
   (a) Winding up or dissolution of the Company
   (b) Sale of all or substantially all of the Company's assets
   (c) Sale of a majority of the Company's shares (change of control)
   (d) Merger or amalgamation where the Company is not the surviving entity

4. The asset sale / merger provisions of clause 3(b)-(d) shall be treated
   as a "deemed liquidation" for the purposes of this clause only if the
   Investor does not receive publicly traded securities of the acquirer.
```

### Exit Rights

```
## EXIT RIGHTS

1. QFR Conversion: Upon a Qualified Financing Round, the Investor's CCPS
   shall automatically convert into Equity Shares at the Conversion Price.
   After conversion, the Investor may sell its Shares subject to the
   transfer restrictions in Clause [X] (Transfer of Shares).

2. IPO: If the Company files for an initial public offering, the Investor's
   CCPS shall convert into Equity Shares immediately before filing. The
   Investor shall have piggyback registration rights.

3. Buyback: If no QFR and no IPO has occurred by the [Nth] anniversary of
   this Agreement, the Investor may require the Company to buy back the
   CCPS at the higher of (a) Fair Market Value, or (b) the Investment
   Amount plus [X]% IRR.

4. Drag-Along: The Investor shall have the right to initiate a Drag-Along
   Sale (Clause [X] of the principal SHA) if a bona fide third-party offer
   is received that values the Company at not less than [X]× the Investment
   Amount.

5. The Investor's exit rights are subject to the FEMA NDI Rules (foreign
   investors: exit at not less than FMV computed as of the exit date).
```

### Information Rights (Enhanced)

```
## INFORMATION RIGHTS

In addition to the information rights in the principal SHA, the Company
shall provide to the Investor:

1. Quarterly financial statements (unaudited) within [30] days of quarter
   end, including profit and loss, balance sheet, cash flow, and management
   commentary.

2. Annual audited financial statements within [90] days of year end.

3. Monthly MIS / KPI dashboard within [15] days of month end.

4. Cap table updates within [15] days of any change.

5. Copies of all board papers at the same time they are circulated to
   directors.

6. Notice of any event that could reasonably be expected to have a material
   adverse effect on the Company, within [2] business days.

7. Inspection rights: The Investor may inspect the Company's books of
   account and statutory registers on reasonable notice.

8. Board observer: If the Investor has not appointed an Investor Director,
   it may appoint a Board Observer who may attend (but not vote at) Board
   meetings and receive all board papers.

9. Information rights under this clause survive until the Investor ceases
   to hold at least [5]% of the issued share capital.
```

### FEMA Compliance Block (Foreign Investors)

For foreign investors, the Drafter inserts:

```
## FEMA COMPLIANCE (RULE 21 — NON-DEBT INSTRUMENTS RULES 2019)

1. The Investor is a person resident outside India within the meaning of
   the Foreign Exchange Management Act 1999.

2. This investment is made under the [Automatic Route / Approval Route]
   of the FEM (Non-Debt Instruments) Rules 2019.

3. Issue Price per Share: Rs. [Amount]
   FMV per Share (as of [Valuation Date]): Rs. [Amount]
   The Issue Price is [not less than] the FMV, in compliance with Rule 21
   of the NDI Rules.

4. The Company shall file Form FC-GPR with the RBI through the FIRMS
   portal within 30 days of allotment.

5. The Company shall issue the shares within 60 days of receipt of the
   Investment Amount, failing which the amount must be refunded.

6. AD Bank: [Name, Branch, Account Number]
   FIRC: [Reference number and date]
```

---

## FEMA currency-watch (Rule 8 compliance)

This skill file SHALL NOT be used if the currency date below is more than 6 months in the past without re-verification:

> **FEMA currency last verified: 2026-05-19**
> **Next verification due: 2026-11-19**

If the current date > next verification due date, this skill FIRES A FALSIFICATION TRIGGER and alerts the user: "FEMA currency-watch expired. Verify RBI Master Direction and NDI Rules before drafting."

---

## Falsification triggers

1. All SHA-STANDARD triggers (Entrenchment §5, RoFR/RoFO, Drag-along §§235-236)
2. **NDI Rules amendment** → re-validate FEMA compliance block, FMV methodology
3. **SEBI (AIF) Regulations amendment** → re-validate AIF investor provisions
4. **RBI Master Direction revision** → re-validate automatic/approval route classification
5. **FC-GPR form revision on FIRMS portal** → re-validate filing instructions
6. **Currency date > 6 months stale** → FIRE FALSIFICATION TRIGGER
7. **Section 62 Companies Act amendment** → re-validate anti-dilution and further issue mechanics
8. **Liquidation preference enforcement shift** (judicial) → re-validate clause language
