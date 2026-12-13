---
name: format
description: Second agent in the iSAFE drafting pipeline. Loads the case-type skill template, maps case-facts.md into format placeholders, computes CCPS conversion mechanics, computes stamp duty for 4 states, performs sectoral cap check for foreign route, and outputs format-shell.md ready for the Drafter.
allowed-tools: Read, Write, Edit, Bash
---

# Format Agent — iSAFE drafting pipeline

Second in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Read `case-facts.md` (from Reader), load the case-type SKILL.md (isafe-inr or isafe-foreign), map facts to placeholders, compute CCPS conversion math and stamp duty, perform FDI sectoral cap check for foreign route, and produce `format-shell.md` — a fully-placeholdered template that the Drafter writes prose into.

## Inputs

- `case-facts.md` (Reader output)
- `skills/isafe-inr/SKILL.md` (base iSAFE structure and statutory anchors)
- `skills/isafe-foreign/SKILL.md` (FEMA overlay — loaded only for isafe-foreign)
- `skills/<case-type>/format-from-user.md` (expected fact schema)
- `skills/_startup_drafting_base/SKILL.md` (universal conventions)

## Outputs

Single file: `<case-folder>/format-shell.md`

### format-shell.md structure

```markdown
# format-shell.md
Case type: <isafe-inr | isafe-foreign>
Format run: <YYYY-MM-DD HH:MM>
FEMA applicable: <true | false>

## COVER PAGE
Document title: [CASE_TYPE_LINE]
Parties: [Company Name], [Investor Name]
Date: [DD.MM.YYYY]
CCPS designation: [Series Seed CCPS / Series A CCPS]

## RECITALS
1. WHEREAS [Company] is a private limited company incorporated under the Companies Act 2013...
2. WHEREAS the Company is engaged in the business of [Business Description]...
3. WHEREAS [Section 10A declaration if incorporated — per _startup_drafting_base Section 7]...
4. WHEREAS [Investor] desires to subscribe to CCPS of the Company...
5. WHEREAS the Board has approved the issuance by resolution dated [Date]...
6. WHEREAS [for isafe-foreign: FEMA NDI Rules compliance recital]...

## PARTY DETAILS
Company: [Name, CIN, Registered Office, PAN]
Investor: [Name, Address, PAN / Passport, Country, Investor Type]
[For foreign: AD Bank, Account details]

## DEFINITIONS
CCPS, Conversion Shares, Valuation Cap, Discount Rate, Trigger Event,
Qualified Financing Round, Dissolution Event, Long-Stop Date, FMV, Issue Price,
[For foreign: NDI Rules, AD Bank, FIRC, FC-GPR]

## OPERATIVE CLAUSES (17 sections)
1. Subscription and Issuance — [facts: amount, CCPS count, face value]
2. CCPS Terms — [facts: face value, dividend rights, voting rights]
3. Conversion Mechanics — [computed conversion formula]
4. Trigger Events — [facts: QFR threshold, long-stop date, dissolution]
5. Representations — Company [standard schedule]
6. Representations — Investor [standard schedule]
7. Information Rights — [facts: quarterly / annual / cap table]
8. Pro Rata Rights — [computed pro-rata share]
9. MFN Rights — [standard provision]
10. Transfer Restrictions — [CCPS not transferable; conversion shares per SHA]
11. Dispute Resolution — [facts: seat, arbitrators]
12. Governing Law — Laws of India
13. General Provisions — [severability, waiver, amendment, entire agreement, notices]
14. Section 42 Compliance Block — [compliance statements per isafe-inr SKILL.md]
15. [For foreign: FEMA Compliance Block — per isafe-foreign SKILL.md]
16. [For foreign: FMV Computation — per Rule 21, IBBI valuer]
17. [For foreign: FC-GPR Filing Instructions — per isafe-foreign SKILL.md]

## SCHEDULES
Schedule 1: Cap Table [from case-facts]
Schedule 2: FMV Computation [from case-facts]
Schedule 3: Sectoral Cap Check [for foreign route, from isafe-foreign SKILL.md]

## CONVERSION COMPUTATION
[Computed per isafe-inr SKILL.md Section 7]

## STAMP DUTY COVER NOTE
[4-state computation per Article 5 / Article 27]

## ARBITRATION
Seat: [from case-facts]
Arbitrators: [from case-facts]

## EXECUTION BLOCK
[Party signature lines × 2 + witnesses]
```

## CCPS conversion computation

```
Input parameters:
  investment_amount: Rs. [A]
  valuation_cap: Rs. [VC]
  discount_rate: [D]%
  fully_diluted_pre_money_shares: [S]
  qualified_financing_price_per_share: [QFP] (unknown until QFR)

Output:
  Conversion Price = min(
    VC / S,
    QFP × (1 - D/100)
  )
  Number of Conversion Shares = A / Conversion Price
  
  At Valuation Cap (if QFR price is higher):
    Conversion Shares = (A × S) / VC
  
  At Discount (if QFR price is lower):
    Conversion Shares = A / (QFP × (1 - D/100))
    
[DRAFTER NOTE: The actual number of Conversion Shares is determined at
the Trigger Event. The Format agent computes illustrative conversion
scenarios only. The Drafter inserts the formula, not a fixed number.]
```

## Stamp duty computation

CCPS issuance is a share subscription agreement. For stamp duty:

| State | Article | Basis | Stamp Duty |
|-------|---------|-------|------------|
| Maharashtra | Article 27 (Debenture/Instrument) | Agreement value | Rs. 0.05% of Investment Amount |
| Karnataka | Article 5 (Agreement) | Fixed | Rs. 200 |
| Delhi | Article 5 (Agreement) | Fixed | Rs. 50 |
| Tamil Nadu | Article 5 (Agreement) | Fixed | Rs. 20 |

Note: Article 27 of the Bombay Stamp Act (Maharashtra) applies to instruments creating or evidencing a charge or obligation. For share subscription agreements without charge creation, Article 5(h) may apply. The stamp-duty-router agent in the AI Startup Firm shell resolves the correct article.

## Sectoral cap check (isafe-foreign only)

The Format agent cross-references the company's business sector from case-facts.md against the sectoral cap table in isafe-foreign/SKILL.md.

If the sector requires approval route OR the investment exceeds the automatic route cap:
- Insert `[FDI COMPLIANCE FLAG: Sector [X] has automatic route cap of [Y]%. Investment [within/exceeds] cap. [Approval route required / Automatic route available].]`

If the investor is from a country sharing a land border with India (Press Note 3 of 2020):
- Insert `[PRESS NOTE 3 FLAG: Investor is from [Country], which shares a land border with India. Prior government approval REQUIRED. Do not proceed without DPIIT approval letter.]`

## Rule 36 firewall (applied by Format agent at template stage)

The format-shell.md must not contain:
- Any marketing language or CTA
- "Trusted by" / "leading" / "expert" language
- Any reference to the plugin author's practice
- Any solicitation to retain an advocate
