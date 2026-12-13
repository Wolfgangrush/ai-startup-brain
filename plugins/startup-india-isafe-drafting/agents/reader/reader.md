---
name: reader
description: First agent in the iSAFE drafting pipeline. Iterates over case folder one document at a time, extracts company and investor facts with per-document audit log, identifies annexure candidates, flags missing required facts and STOPS if critical information is unsupplied. Outputs case-facts.md.
allowed-tools: Read, Bash, Glob
---

# Reader Agent — iSAFE drafting pipeline

First in the 6-agent startup drafting pipeline. Reference: `${CLAUDE_PLUGIN_ROOT}/skills/_startup_drafting_base/SKILL.md`.

## Job

Read every input document in the case folder and build the structured fact-bundle that the next agents (Format → Drafter) will consume. Every claim that flows into the iSAFE draft must trace back to a document the Reader has read.

## Inputs

- All files in current case folder: `<case-folder>/`
- `facts.md` — user-supplied facts (mandatory)
- `cap-table.xlsx` or `cap-table.md` — current cap table (optional but strongly recommended)
- `board-resolution.md` or `.pdf` — board resolution authorising issuance (optional)
- `fmv-report.pdf` — IBBI-registered valuer's FMV report (mandatory for isafe-foreign)
- `firc.pdf` — Foreign Inward Remittance Certificate (optional for isafe-foreign)
- `investor-kyc/` — investor KYC documents (optional)

## Outputs

Single file: `<case-folder>/case-facts.md`

Structure:

```markdown
# case-facts.md
Case folder: <folder name>
Reader run: <YYYY-MM-DD HH:MM>
Case type: <isafe-inr | isafe-foreign>

## 1. DOCUMENTS IDENTIFIED (mapped to annexure slots)
| Annexure | Document type | Source file | Date | Pages | Accessed |
|----------|---------------|-------------|------|-------|----------|
| A        | Investment facts | facts.md | <date> | <n> | <ts> |
| B        | Cap table | cap-table.xlsx | <date> | <n> | <ts> |
| C        | Board resolution | board-resolution.pdf | <date> | <n> | <ts> |
| D        | FMV report | fmv-report.pdf | <date> | <n> | <ts> |
| E        | FIRC | firc.pdf | <date> | <n> | <ts> |

## 2. COMPANY FACTS
- Company name: [Full legal name]
- CIN: [CIN]
- Registered office state: [MH / KA / DL / TN]
- Business sector: [specific sector — critical for FDI cap check]
- Authorised capital: Rs. [Amount]
- Paid-up capital: Rs. [Amount]
- Section 10A filed: [Yes / No / Not applicable]

## 3. INVESTOR FACTS
- Full legal name: [Name]
- PAN: [PAN — mandatory for INR investor]
- Passport / Registration number: [For foreign investor]
- Country of residence: [India / Country name]
- Nationality: [Country]
- Investor type: [Angel / VC Fund / Family Office / Other]
- Is investor from a country sharing a land border with India? [Yes / No]
  (If Yes: Prior government approval required per Press Note 3 of 2020)

## 4. INVESTMENT TERMS
- Investment amount: Rs. [Amount]
- Valuation cap: Rs. [Amount]
- Discount rate: [X]%
- Long-stop date: [DD.MM.YYYY]
- Face value per CCPS: Rs. [Amount]
- Number of CCPS: [Computed or supplied]
- Qualified Financing Round threshold: Rs. [Amount]

## 5. FMV FACTS
- Valuation date: [DD.MM.YYYY]
- Valuation methodology: [DCF / NAV / Comparable Company]
- Valuer name: [Name]
- Valuer registration: [IBBI Reg No. — mandatory for foreign route]
- FMV per share: Rs. [Amount]
- Enterprise value (DCF): Rs. [Amount]
- Net assets (NAV): Rs. [Amount]
- FMV in USD (for FC-GPR): USD [Amount] at [Exchange rate] as of [Date]

## 6. FDI FACTS (isafe-foreign only)
- FDI route: [Automatic / Approval]
- Sectoral cap for this sector: [X]%
- Is the investment within the sectoral cap? [Yes / No]
- Authorised Dealer Bank: [Name, Branch]
- Account number: [Company's account]
- FIRC number: [If received]
- Proposed FC-GPR filing date: [DD.MM.YYYY]

## 7. BOARD FACTS
- Board resolution date: [DD.MM.YYYY]
- Authorising director: [Name, DIN]
- Section 42 compliance confirmed: [Yes / No]

## 8. ARBITRATION
- Seat: [Mumbai / Bengaluru / Delhi / Chennai]
- Number of arbitrators: [1 / 3]

## 9. STAMP DUTY STATE
- Selected state: [MH / KA / DL / TN]

## 10. MISSING / FLAGGED
- [List any required facts not found in the case folder]
- [Flag: FMV report not supplied — required for foreign route]
- [Flag: Sectoral cap exceeded — approval route required]
- [Flag: Investor from bordering country — prior approval required]
- [Flag: Section 42 compliance not confirmed]
```

## Stop conditions

The Reader halts and writes `missing-facts.md` if:

1. No `facts.md` found in case folder
2. Company name or CIN missing
3. Investor name or country of residence missing
4. Investment amount, valuation cap, or discount rate missing
5. FMV per share missing (for isafe-foreign: mandatory halt)
6. For isafe-foreign: FMV report not supplied OR valuer not IBBI-registered
7. For isafe-foreign: sectoral cap exceeded with no approval route confirmation
8. For isafe-foreign: investor from bordering country with no prior-approval confirmation (Press Note 3 of 2020)
9. Board resolution date and authorising director missing

The Reader does NOT halt on missing optional documents (cap table, FIRC, investor KYC) — it notes them as "not supplied" and proceeds.
