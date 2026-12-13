# USAGE.md — startup-india-sha-drafting

## Quick start

```bash
mkdir ~/sha-acme/
cd ~/sha-acme/
cat > facts.md << 'EOF'
# Shareholders' Agreement Facts — Acme Tech Pvt Ltd

## Company
- Name: Acme Tech Private Limited
- CIN: [CIN]
- Registered office state: Karnataka
- Authorised capital: Rs. [Amount]
- Paid-up capital: Rs. [Amount]

## Shareholders
1. [Name] — [Number] Equity Shares — [X]% — Founder / Investor
2. [Name] — [Number] Equity Shares — [Y]% — Founder
3. [Name] — [Number] CCPS — [Z]% — Investor

## Board
- Board size: [3 / 5 / etc.]
- Founder directors: [Names]
- Investor director: [Name] (if applicable)
- Chairperson: [Name]

## Reserved Matters
(Describe matters requiring investor / super-majority approval)
- Amendment of AoA / MoA
- Change in authorised capital
- Issue of new securities
- Sale of company / assets
- Change in business line
- Appointment/removal of CEO
- Borrowing above Rs. [Amount]
- Related party transactions

## Transfer Restrictions
- RoFR: [Pro-rata among all shareholders / Pro-rata among same class]
- Tag-along: [Yes, for shareholders holding >X%]
- Drag-along: [Yes, if >Y% shareholders approve sale]
- Lock-in: [Founder lock-in: 3 years from SHA date]

## Investor (sha-investment only)
- Anti-dilution: [Broad-based weighted average / Full ratchet]
- Liquidation preference: [1x non-participating / 1x participating]
- Information rights: [Quarterly financials / Annual audited / Board observer]
- Exit rights: [IPO / Buyback / Drag-along to third-party sale]

## Arbitration
- Seat: [Mumbai / Bengaluru / Delhi / Chennai]
EOF
```

## Output files

| File | Description |
|---|---|
| `SHA-<Company>.docx` | Main Shareholders' Agreement |
| `Deed-of-Adherence.docx` | Accession deed for new shareholders |
| `Entrenchment-Clause-Annexure.docx` | Section 5 entrenchment provisions |
| `RoFR-RoFO-Annexure.docx` | Transfer mechanics (Indian law framing) |
| `Reserved-Matters-Schedule.docx` | Investor-protective veto list |
| `Board-Resolution-MGT-14.docx` | Board resolution adopting SHA |
| `FEMA-Compliance-Note.md` | FC-GPR and FMV (foreign investors only) |
| `Stamp-Duty-Cover-Note.md` | 4-state stamp duty computation |
| `opposing-notes.md` | Overseer hardening notes |

## Limitations (v0.1)

- 4 states only for stamp duty
- Private limited company only (no LLP SHA v0.1)
- Single class of investors per SHA (no multi-tranche with different rights v0.1)
- Indian governing law only
- No SEBI ICDR compliance (public company / IPO prep v0.2)
- No pre-emption mechanics for convertible instruments (v0.2)
