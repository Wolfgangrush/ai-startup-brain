# USAGE.md — startup-india-isafe-drafting

## Quick start

```bash
mkdir ~/isafe-acme/
cd ~/isafe-acme/
cat > facts.md << 'EOF'
# iSAFE Investment Facts — Acme Tech Pvt Ltd

## Company
- Company name: Acme Tech Private Limited
- CIN: [Corporate Identity Number]
- Registered office state: Karnataka
- Business: SaaS analytics platform for Indian MSMEs
- Current authorised capital: Rs. 10,00,000
- Current paid-up capital: Rs. 5,00,000
- Current cap table: [Founder 1: 60%, Founder 2: 40%]

## Investor
- Investor name: [Individual Name / Fund Name]
- Investor type: [Indian Angel / Indian VC / Foreign Angel / Foreign VC]
- Investor PAN (Indian): [PAN] or Passport number (foreign): [Passport]
- Investor country of residence: [India / USA / Singapore / etc.]
- Investment amount: Rs. [Amount]
- Valuation cap: Rs. [Amount]
- Discount rate: [%] (standard: 20%)
- Long-stop date: [DD.MM.YYYY] (typically 3-5 years from investment)

## Investment Route
- Route: [INR / Foreign]
- Sector: [Technology / Services / Manufacturing / etc.]
- FDI sectoral cap: [Automatic route up to 100% for most tech sectors]
- Authorised dealer bank: [Bank name and branch]

## Valuation
- FMV per share as of [date]: Rs. [Amount]
- Valuation methodology: [DCF / NAV / Comparable Company]
- Valuer: [Name of registered valuer (IBBI-registered)]

## Board
- Board resolution date: [DD.MM.YYYY]
- Authorising director: [Name and DIN]
EOF

# In Claude Code: "draft isafe inr in ~/isafe-acme/"
```

## Case-type selection

| If you need | Use skill | Trigger phrase |
|---|---|---|
| INR investment iSAFE | `isafe-inr` | "draft isafe inr" |
| Foreign investment iSAFE | `isafe-foreign` | "draft isafe foreign" |

## Output files

| File | Description |
|---|---|
| `iSAFE-Instrument-<Company>-<Investor>.docx` | Main iSAFE instrument with CCPS terms |
| `CCPS-Term-Sheet.docx` | Summary term sheet for the iSAFE round |
| `PAS-3-Stub.docx` | Return of Allotment stub (Form PAS-3) |
| `MGT-14-Resolution.docx` | Board resolution approving issuance |
| `FMV-Valuation-Annexure.md` | FMV computation (DCF/NAV methodology) |
| `FC-GPR-Stub.docx` | Foreign investment: FC-GPR filing stub (FIRMS portal) |
| `FEMA-Compliance-Note.md` | Foreign investment: FEMA Rule 21 checklist |
| `Stamp-Duty-Cover-Note.md` | 4-state stamp duty computation |
| `opposing-notes.md` | Overseer hardening notes |

## FEMA currency-watch

This plugin touches FEMA. The currency date in NOTICE.md and each skill file is **2026-05-19**. If you are using this plugin >6 months after this date, verify:

- RBI Master Direction on Foreign Investment in India (most recent)
- FEM (Non-Debt Instruments) Rules 2019 amendments
- FC-GPR form version on FIRMS portal
- Sectoral caps for your industry

The AI Startup Firm shell's `fema-rules` agent automates this check once built (Phase 3).

## Limitations (v0.1)

- 4 states only for stamp duty
- CCPS only (no CCD, no OCPS v0.1)
- DCF and NAV FMV methodologies only (no Market Multiple, no CCM v0.1)
- FC-GPR stub is a draft; actual filing must be on FIRMS portal by authorised dealer bank
- Single investor per instrument (multi-investor round = one iSAFE per investor)
- INR and USD only (no EUR, GBP, SGD v0.1)
