---
name: isafe-foreign
description: Draft an iSAFE instrument (CCPS structure) for foreign investment in an Indian startup. Extends isafe-inr with FEMA Rule 21 FMV computation, FC-GPR filing stub, RBI Master Direction compliance, and sectoral cap check. Auto-fires on "draft isafe foreign" or "isafe foreign investor" or "fema isafe".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# iSAFE (CCPS) — Foreign Investment — Draft Skill

Extends: `skills/isafe-inr/SKILL.md` · `skills/_startup_drafting_base/SKILL.md`

**FEMA currency-watch: Currency last verified 2026-05-19. Verify if >6 months stale.**

## Case-type metadata

```yaml
case_type_line: iSAFE INSTRUMENT (FOREIGN INVESTMENT — CCPS)
case_short_code: ISAFE-FOREIGN
instrument_type: Compulsorily Convertible Preference Shares (CCPS)
statutory_anchors:
  - All ISAFE-INR anchors (Companies Act 2013 Sections 42, 62)
  - FEM (Non-Debt Instruments) Rules 2019 (Rule 21)
  - RBI Master Direction on Foreign Investment in India
  - Form FC-GPR (FIRMS portal)
  - Foreign Exchange Management Act 1999
  - Income Tax Act 1961 (Section 56(2)(x) — FMV)
  - Companies Act 2013 (Section 42 — 200-person cap applies)
investor_type: Foreign (non-resident)
fema_applicable: true
fema_currency_last_verified: 2026-05-19
```

## Additional sections (beyond isafe-inr)

The foreign investment iSAFE adds these sections after the standard iSAFE instrument:

### FEMA Compliance Block

```
## FEMA COMPLIANCE (RULE 21 — NON-DEBT INSTRUMENTS RULES 2019)

1. This investment is made under the Foreign Exchange Management
   (Non-Debt Instruments) Rules 2019, as amended ("NDI Rules").

2. The CCPS issued under this iSAFE Instrument are "equity instruments"
   within the meaning of Rule 2(h) of the NDI Rules (being fully and
   mandatorily convertible into equity shares).

3. The investment is made under the [Automatic Route / Approval Route]
   of the NDI Rules. [Sectoral cap: up to [X]% under Automatic Route.]

4. The Investment Amount is received through normal banking channels
   into the Company's [Authorised Dealer Bank Name, Branch] for
   credit to the Company's [Account Number].

5. The Conversion Shares, when issued upon the occurrence of a Trigger
   Event, shall be equity shares (not CCPS), and shall be issued at a
   price not less than the Fair Market Value computed as of the
   date of issuance of the CCPS under this Instrument.

6. THE COMPANY SHALL:
   (a) File Form FC-GPR with the Reserve Bank of India through the
       FIRMS portal within 30 days of allotment of CCPS.
   (b) Report the conversion of CCPS into equity shares by filing a
       fresh Form FC-GPR within 30 days of such conversion.
   (c) Maintain a Foreign Inward Remittance Certificate (FIRC) for
       the Investment Amount received.
```

### FMV computation (Foreign route — Rule 21)

For foreign investment, FMV must be computed by an IBBI-registered valuer per Rule 21(2) of the NDI Rules:

```
## FAIR MARKET VALUE (FMV) COMPUTATION — RULE 21

The FMV of the equity shares of the Company has been computed as of
[Valuation Date] by [Valuer Name], a registered valuer under the
Insolvency and Bankruptcy Board of India (IBBI), Registration No. [Reg No.].

Valuation methodology: [DCF / NAV / Comparable Company / Market Multiple]

Computation:
- Enterprise Value (DCF): Rs. [Amount]
- Less: Net Debt: Rs. [Amount]
- Equity Value: Rs. [Amount]
- Fully Diluted Shares: [Number] (including effect of this iSAFE)
- FMV per share: Rs. [Amount]

The CCPS are being issued at Rs. [Issue Price] per share, which is
[at / above] the FMV computed above, in compliance with Rule 21 of
the NDI Rules.
```

### FC-GPR Filing Instructions

The Drafter appends an FC-GPR filing instruction block:

```
## FC-GPR FILING INSTRUCTIONS

The Company must file Form FC-GPR on the FIRMS portal
(https://firms.rbi.org.in/) within 30 days of allotment of CCPS.

Information required for FC-GPR:
1. CIN: [CIN]
2. Investor name and country of residence: [Name], [Country]
3. Investment amount: Rs. [Amount] (USD [Amount])
4. Instrument: CCPS (Compulsorily Convertible Preference Shares)
5. FMV per share: Rs. [FMV]
6. Issue price per share: Rs. [Issue Price]
7. Number of CCPS issued: [Number]
8. Face value per CCPS: Rs. [Face Value]
9. Conversion ratio: 1 CCPS = [N] Equity Shares
10. FIRC reference: [Bank, Date, Amount]
11. KYC documents: [Investor passport / registration certificate]

[DRAFTER NOTE: The FC-GPR must be filed by the Authorised Dealer
Bank or by the Company with AD Bank certification. This plugin
provides the data; the actual FIRMS portal filing is the
Company's responsibility.]
```

### Sectoral cap check

The Format agent checks the company's sector against the FDI sectoral cap schedule:

| Sector | Automatic Route cap | Notes |
|---|---|---|
| IT / Software / SaaS | 100% | No conditions |
| E-commerce (marketplace) | 100% | Subject to Press Note 3 (2020) conditions |
| Food product retail (manufactured in India) | 100% | Subject to FSSAI |
| Defence | 74% | Above 74% requires government approval |
| Insurance | 74% | Subject to IRDAI |
| Banking (private) | 74% | Subject to RBI |
| NBFC | 100% | Subject to RBI minimum capitalisation |
| Print media | 26% | Government approval above 26% |
| Real estate / construction | 100% | Lock-in and minimum area conditions |
| Agricultural activities | 0% | Prohibited (except specific exemptions) |

If the sector is not in the automatic route 100% list, the Drafter inserts a compliance flag.

---

## FEMA currency-watch (Rule 8 compliance)

This skill file SHALL NOT be used if the currency date below is more than 6 months in the past without re-verification:

> **FEMA currency last verified: 2026-05-19**
> **Next verification due: 2026-11-19**

If the current date > next verification due date, this skill FIRES A FALSIFICATION TRIGGER and alerts the user: "FEMA currency-watch expired. Verify RBI Master Direction and NDI Rules before drafting."

---

## Falsification triggers

1. All ISAFE-INR triggers (Section 42, Rule 13, PAS-3/MGT-14, Stamp Act, IT Act)
2. **NDI Rules amendment** → re-validate FEMA compliance block, FMV methodology, sectoral caps
3. **RBI Master Direction revision** → re-validate automatic/approval route classification
4. **FC-GPR form revision on FIRMS portal** → re-validate filing instructions
5. **Sectoral cap change** (DPIIT press note) → re-validate cap check
6. **Currency date > 6 months stale** → FIRE FALSIFICATION TRIGGER
7. **FMV methodology change** (IBBI / RBI notification) → re-validate computation
8. **New country added to bordering-country prior-approval list** (Press Note 3 of 2020) → flag investor nationality check
