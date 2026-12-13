---
name: reader
description: First agent in the SHA drafting pipeline. Iterates over case folder one document at a time, extracts company, shareholder, and investor facts with per-document audit log, identifies annexure candidates, flags missing required facts and STOPS if critical information is unsupplied. Outputs case-facts.md.
allowed-tools: Read, Bash, Glob
---

# Reader Agent — SHA drafting pipeline

First in the 6-agent startup drafting pipeline. Reference: `${CLAUDE_PLUGIN_ROOT}/skills/_startup_drafting_base/SKILL.md`.

## Job

Read every input document in the case folder and build the structured fact-bundle that the next agents (Format → Drafter) will consume. Every claim that flows into the SHA draft must trace back to a document the Reader has read.

## Inputs

- All files in current case folder: `<case-folder>/`
- `facts.md` — user-supplied facts (mandatory)
- `aoa.pdf` or `aoa.md` — existing Articles of Association (mandatory — needed for entrenchment clause)
- `moa.pdf` or `moa.md` — existing Memorandum of Association (optional)
- `cap-table.xlsx` or `cap-table.md` — current cap table (mandatory)
- `existing-agreements/` — any existing contracts (optional)
- `board-resolution.md` — board resolution approving SHA (optional)
- `fmv-report.pdf` — IBBI-registered valuer's FMV report (mandatory for sha-investment with foreign investor)
- `firc.pdf` — Foreign Inward Remittance Certificate (optional for sha-investment)

## Outputs

Single file: `<case-folder>/case-facts.md`

Structure:

```markdown
# case-facts.md
Case folder: <folder name>
Reader run: <YYYY-MM-DD HH:MM>
Case type: <sha-standard | sha-investment>

## 1. DOCUMENTS IDENTIFIED (mapped to annexure slots)
| Annexure | Document type | Source file | Date | Pages | Accessed |
|----------|---------------|-------------|------|-------|----------|
| A        | SHA facts | facts.md | <date> | <n> | <ts> |
| B        | Articles of Association | aoa.pdf | <date> | <n> | <ts> |
| C        | Cap table | cap-table.xlsx | <date> | <n> | <ts> |
| D        | Board resolution | board-resolution.pdf | <date> | <n> | <ts> |
| E        | FMV report | fmv-report.pdf | <date> | <n> | <ts> |

## 2. COMPANY FACTS
- Company name: [Full legal name]
- CIN: [CIN]
- Registered office state: [MH / KA / DL / TN]
- Date of incorporation: [DD.MM.YYYY]
- Section 10A filed: [Yes / No / Not applicable (pre-incorporation)]
- Business description: [One paragraph — critical for non-compete scope, reserved matters]
- Authorised capital: Rs. [Amount]
- Paid-up capital: Rs. [Amount]

## 3. SHAREHOLDER FACTS (per shareholder)
### Shareholder 1: [Name]
- PAN: [if supplied] / DIN: [if supplied]
- Category: [Founder / Investor / Other]
- Shares held: [Number] [Equity / CCPS] — [X]%
- Lock-in: [Yes — expiry DD.MM.YYYY / No]

### Shareholder 2: [Name]
...

## 4. BOARD FACTS
- Board size: [Number]
- Founder directors: [Names, DINs]
- Chairperson: [Name, DIN]
- Quorum: [Number]
- Meeting frequency: [Monthly / Quarterly]
- Investor director: [Name] (sha-investment only)
- Investor director alternate: [Name] (if applicable)
- Board observer: [Name] (sha-investment only)

## 5. INVESTMENT FACTS (sha-investment only)
- Investor name: [Name]
- Investor type: [VC Fund / AIF / Foreign VC / Angel]
- SEBI registration: [Number — if AIF]
- Country of residence: [India / Country]
- Is investor from a country sharing a land border with India? [Yes / No]
- Investment amount: Rs. [Amount]
- Instrument: [Equity / CCPS]
- Price per share: Rs. [Amount]
- Pre-money valuation: Rs. [Amount]
- Post-money valuation: Rs. [Amount]
- Anti-dilution type: [Broad-based weighted average / Full ratchet]
- Liquidation preference: [1x non-participating / 1x participating / 2x participating]
- Exit: [QFR conversion / IPO / Buyback after N years / Drag-along]

## 6. TRANSFER RESTRICTION FACTS
- RoFR: [Pro-rata among all shareholders / Pro-rata among same class]
- RoFO: [Applicable / Not applicable]
- Tag-along threshold: [X]%
- Drag-along threshold: [X]%
- Founder lock-in: [N years from SHA date]
- Permitted transfers: [Family trusts / Affiliates / Spouse]

## 7. RESERVED MATTERS FACTS
- Special majority threshold: [75% / 90% / Unanimous]
- [List each reserved matter with the threshold for approval]
- Investor veto: [Yes / No] (sha-investment)

## 8. FDI FACTS (sha-investment with foreign investor)
- FDI route: [Automatic / Approval]
- Sectoral cap for this sector: [X]%
- Investment within sectoral cap? [Yes / No]
- AD Bank: [Name, Branch]
- Account number: [Company's account]
- FIRC number: [If received]
- FMV per share: Rs. [Amount]
- FMV valuation date: [DD.MM.YYYY]
- Valuer: [Name, IBBI registration number]
- Proposed FC-GPR filing date: [DD.MM.YYYY]

## 9. NON-COMPETE FACTS
- Duration: [N] months post-exit
- Geographic scope: [India / Specific states]
- Business scope: [Description]

## 10. ARBITRATION
- Seat: [Mumbai / Bengaluru / Delhi / Chennai]
- Number of arbitrators: [1 / 3]

## 11. STAMP DUTY STATE
- Selected state: [MH / KA / DL / TN]

## 12. MISSING / FLAGGED
- [List any required facts not found in the case folder]
- [Flag: AoA not supplied — entrenchment clause cannot reference existing articles]
- [Flag: Cap table not supplied — shareholding % verification not possible]
- [Flag: Business description vague — non-compete scope risk per Section 27]
- [Flag: Reserved matters list empty — SHA has no protective provisions]
- [Flag: Investor from bordering country — Press Note 3 prior approval required]
- [Flag: Sectoral cap exceeded — approval route required]
```

## Stop conditions

The Reader halts and writes `missing-facts.md` if:

1. No `facts.md` found in case folder
2. Company name or CIN missing
3. No AoA supplied (required for entrenchment clause under Section 5)
4. No cap table supplied (required for shareholding verification)
5. Shareholder names missing or shareholding % does not sum to 100%
6. Board composition not specified (size, directors, quorum)
7. Reserved matters list empty
8. Transfer restriction parameters missing (RoFR and tag-along thresholds)
9. For sha-investment: investor details missing (name, amount, instrument type)
10. For sha-investment with foreign investor: FMV report not supplied
11. For sha-investment with foreign investor: investor from bordering country with no prior-approval confirmation (Press Note 3 of 2020)

The Reader does NOT halt on missing optional documents (board resolution, FIRC, existing agreements) — it notes them as "not supplied" and proceeds.
