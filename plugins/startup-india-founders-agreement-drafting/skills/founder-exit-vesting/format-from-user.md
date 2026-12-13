# format-from-user.md — founder-exit-vesting

## Facts the user must supply

Create a `facts.md` file in the case folder. The Format agent reads this file and maps each fact to the template placeholder.

### Required facts

```markdown
# Co-founder Exit — Facts

## Departing Founder
- Full legal name: [Name as on PAN/Aadhaar]
- PAN: [PAN]
- DIN: [DIN if director]
- Role: [CEO / CTO / COO / etc.]
- Date of joining / Founders' Agreement date: [DD.MM.YYYY]

## Shareholding
- Total shares held: [Number]
- Class: [Equity / CCPS / Both]
- Percentage of fully diluted capital: [%]
- Date of allotment: [DD.MM.YYYY]
- Issue price per share: [Rs.]
- FMV at date of allotment: [Rs. per share]
- Were shares issued as sweat equity under Section 56? [Yes / No]
- If sweat equity: valuation report date and valuer name

## Vesting Schedule
- Vesting start date: [DD.MM.YYYY]
- Total vesting period: [Months. Standard: 48]
- Cliff period: [Months. Standard: 12]
- Vested shares as of today: [Number]
- Unvested shares as of today: [Number]

## Departure
- Proposed exit date: [DD.MM.YYYY]
- Last working day: [DD.MM.YYYY]
- Resignation letter date: [DD.MM.YYYY]
- Leaver classification: [Good Leaver / Bad Leaver / Intermediate Leaver]
- Reason for departure: [Brief description]

## Founders' Agreement / SHA
- Date of Founders' Agreement: [DD.MM.YYYY]
- Leaver provisions reference: [Clause number from Founders' Agreement]
- Any specific exit terms agreed: [Describe or "None"]

## Continuing Founders
(Repeat for each)
- Name: [Full legal name]
- Current shareholding: [Number and %]
- Will they purchase departing founder's shares? [Yes / No]
- If yes: pro-rata or specific allocation?

## Company
- Company name: [Full legal name]
- CIN: [Corporate Identity Number]
- Registered office state: [Maharashtra / Karnataka / Delhi / Tamil Nadu]
- Has company filed Section 10A (INC-20A)? [Yes / No]

## Tax
- FMV per share as of exit date (or most recent valuation): [Rs.]
- Has company obtained independent tax advice for this exit? [Yes / No]

## Arbitration
- Seat per Founders' Agreement: [Mumbai / Bengaluru / Delhi / Chennai]
```

### Optional supporting documents

Place these in the case folder:

- `founders-agreement.pdf` — the signed Founders' Agreement (required)
- `cap-table.xlsx` — current cap table
- `valuation-report.pdf` — most recent FMV valuation report (required if sweat equity)
- `board-resolution-template.md` — any specific Board resolution language required
- `share-certificates/` — scanned copies of share certificates held by departing founder
