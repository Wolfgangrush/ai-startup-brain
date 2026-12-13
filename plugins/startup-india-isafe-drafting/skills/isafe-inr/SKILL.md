---
name: isafe-inr
description: Draft an iSAFE instrument (CCPS structure) for INR investment in an Indian startup. Companies Act 2013 Section 42 Private Placement, Section 62(1)(c) Preferential Allotment, Form PAS-3, Form MGT-14, CCPS conversion mechanics. Auto-fires on "draft isafe inr" or "isafe india investor".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# iSAFE (CCPS) — INR Investment — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md` (shared across all IN-startup plugins)

**FEMA currency-watch: Currency last verified 2026-05-19. Verify if >6 months stale.**

## Case-type metadata

```yaml
case_type_line: iSAFE INSTRUMENT (INDIA SIMPLE AGREEMENT FOR FUTURE EQUITY)
case_short_code: ISAFE-INR
instrument_type: Compulsorily Convertible Preference Shares (CCPS)
statutory_anchors:
  - Companies Act 2013 (Section 42 — Private Placement)
  - Companies Act 2013 (Section 62(1)(c) — Preferential Allotment)
  - Companies (Share Capital and Debentures) Rules 2014 (Rule 13)
  - Form PAS-3 (Return of Allotment)
  - Form MGT-14 (Filing of Board Resolution)
  - Indian Contract Act 1872
  - Arbitration and Conciliation Act 1996
  - Indian Stamp Act 1899
investor_type: Indian resident (INR)
fema_applicable: false
```

## iSAFE instrument structure

The iSAFE is structured as a CCPS subscription agreement with the following sections:

1. **Cover Page** — iSAFE Instrument title, parties, date, CCPS designation
2. **Recitals** — background of the company, the investor, the investment, the CCPS structure
3. **Definitions** — CCPS, Conversion Shares, Valuation Cap, Discount Rate, Trigger Event, Qualified Financing Round, Dissolution Event, Long-Stop Date, FMV
4. **Subscription and Issuance** — investor subscribes, company issues CCPS
5. **CCPS Terms** — face value, conversion ratio, dividend rights (pari passu with equity), voting rights (on resolutions affecting CCPS), liquidation preference (at par with equity for iSAFE)
6. **Conversion Mechanics** — trigger events, conversion ratio formula, valuation cap application, discount application
7. **Conversion Ratio Formula**:
   ```
   Conversion Price = lower of:
     (a) Valuation Cap / Fully Diluted Pre-Money Shares, OR
     (b) Qualified Financing Price × (1 - Discount Rate)
   
   Number of Conversion Shares = Investment Amount / Conversion Price
   ```
8. **Trigger Events** — (a) Qualified Financing Round (next priced equity round ≥ Rs. [Threshold]), (b) Dissolution / Liquidation, (c) Long-Stop Date (if no QFR by [date])
9. **Representations and Warranties** — company: due incorporation, authority, no conflict, cap table accurate, IP ownership, no litigation
10. **Investor Representations** — accredited investor, own due diligence, investment risk acknowledged
11. **Information Rights** — quarterly unaudited financials, annual audited financials, cap table updates
12. **Pro Rata Rights** — investor's right to participate in next round up to pro-rata share
13. **MFN (Most Favoured Nation)** — if company issues a subsequent iSAFE with more favourable terms, investor may elect to adopt those terms
14. **Transfer Restrictions** — CCPS not transferable without company consent; conversion shares subject to SHA transfer restrictions
15. **Dispute Resolution** — Arbitration per Arbitration Act 1996, seat per case-facts
16. **Governing Law** — Laws of India
17. **Execution** — Parties, witnesses

## Section 42 Compliance

The Drafter inserts a compliance block:

```
## SECTION 42 PRIVATE PLACEMENT COMPLIANCE

The Company confirms:
1. The offer and issuance of CCPS under this iSAFE Instrument is made
   in compliance with Section 42 of the Companies Act 2013 (Private
   Placement), read with Rule 14 of the Companies (Prospectus and
   Allotment of Securities) Rules 2014.
2. The offer is made to not more than 200 persons in the aggregate
   in a financial year (excluding QIBs and ESOP allottees).
3. The Company shall file Form PAS-3 (Return of Allotment) with the
   Registrar of Companies within 30 days of allotment of CCPS.
4. The Company shall file Form MGT-14 with the Registrar of Companies
   within 30 days of the Board Resolution approving the issuance.
5. The Company maintains a complete record of private placement offers
   in Form PAS-5.
```

## FMV computation (INR route)

For INR investment, FMV is computed per Section 56(2)(x) of the Income Tax Act 1961:

```
FMV = higher of:
  (a) Book value per share (NAV method): (Net Assets) / (Paid-up Shares)
  (b) DCF value per share: Discounted Cash Flow valuation / Fully Diluted Shares
  
[DRAFTER NOTE: For INR investment, the FMV determines whether shares are
issued at a premium or discount. Shares issued below FMV attract tax under
Section 56(2)(x) in the hands of the company as income from other sources.]
```

---

## Falsification triggers

1. **Companies Act Section 42 amendment** → re-validate private placement compliance
2. **Companies (Share Capital) Rules amendment** → re-validate CCPS terms, Rule 13
3. **RBI / MCA clarification on iSAFE enforceability** → halt + STOP_AND_ASK.md
4. **PAS-3 / MGT-14 form revision** → re-validate stub structure
5. **Stamp Act schedule change** in any of 4 states → re-compute (Article 5 / 27)
6. **Income Tax Act Section 56(2)(x) amendment** → re-validate FMV computation
7. **Arbitration Act amendment** → re-validate dispute resolution clause
