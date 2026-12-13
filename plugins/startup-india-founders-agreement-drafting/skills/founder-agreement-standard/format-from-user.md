# format-from-user.md — founder-agreement-standard

## Facts the user must supply

Create a `facts.md` file in the case folder. The Format agent reads this file and maps each fact to the template placeholder.

### Required facts

```markdown
# Founders' Agreement — Facts

## Company
- Company name: [Full legal name or proposed name]
- Incorporation status: [Not yet incorporated / Incorporated on DD.MM.YYYY]
- CIN (if incorporated): [Corporate Identity Number]
- Registered office address: [Full address with state]
- Registered office state: [Maharashtra / Karnataka / Delhi / Tamil Nadu]
- Business description: [One paragraph. Be specific — determines non-compete scope.]

## Founders
(Repeat for each founder, 2-4 total)

### Founder 1
- Full legal name: [Name as on PAN/Aadhaar]
- Residential address: [Full address]
- Email: [Email for notices]
- PAN: [PAN if available]
- DIN: [DIN if director]
- Role: [CEO / CTO / COO / CFO / Other]
- Equity percentage: [Whole number %]
- Initial capital contribution: [Cash Rs. X / IP (describe) / Sweat equity]
- Vesting cliff months: [Standard: 12]
- Vesting total months: [Standard: 48]

## IP Assets (pre-incorporation)
(List each IP asset)
- Asset: [Description + current owner founder]
- Type: [Code / Design / Brand / Invention / Data / Domain name]
- Registration: [Registered? Application number? Unregistered?]

## Arbitration
- Seat: [Mumbai / Bengaluru / Delhi / Chennai]
- Number of arbitrators: [1 / 3]

## Special Clauses (optional)
- Non-compete duration: [Months. Standard: 12. Must be reasonable per Section 27.]
- Non-compete geographic scope: [Standard: India]
- Non-solicitation duration: [Months. Standard: 12.]
- Decision-making thresholds: [Describe if different from standard unanimous/majority split]
- Acceleration triggers: [Change of control? Founder removal without cause? Other?]
- Additional recitals: [Any specific background facts to include]
```

### Optional supporting documents

Place these in the case folder — the Reader will ingest them:

- `existing-mou.md` or `.pdf` — any existing MOU or handshake agreement between founders
- `cap-table.xlsx` — current cap table (if post-incorporation)
- `ip-registry.md` — detailed IP asset inventory
- `existing-agreements/` — any existing contracts relevant to the founders' relationship

### Stamp duty state selection

At draft time, the Format agent asks which state's stamp duty applies. The user selects one of: Maharashtra, Karnataka, Delhi, Tamil Nadu. The Cover Note computes for all 4 states but highlights the selected state.
