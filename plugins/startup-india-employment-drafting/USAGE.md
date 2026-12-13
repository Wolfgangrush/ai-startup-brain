# USAGE.md — startup-india-employment-drafting

## Quick start

```bash
mkdir ~/employment-acme/
cd ~/employment-acme/
cat > facts.md << 'EOF'
# Employment Facts — Acme Tech Pvt Ltd

## Company
- Name: Acme Tech Private Limited
- CIN: [CIN]
- Registered office state: Karnataka
- Nature of business: [SaaS / E-commerce / Manufacturing / etc.]
- Number of employees: [<10 / 10-20 / 20-100 / >100]
- Shops & Establishments registration number: [Number]

## Employee
- Name: [Name]
- PAN: [PAN]
- Aadhaar: [Aadhaar — optional for EPF]
- Position: [Software Engineer / Product Manager / etc.]
- Department: [Engineering / Product / Sales / etc.]
- Date of joining: [DD.MM.YYYY]
- Location of work: [City, State]
- Previous employer: [Name] (for EPF transfer)

## Salary (CTC)
- Basic salary: Rs. [Amount] per month (typically 40-50% of CTC)
- HRA: Rs. [Amount] per month (typically 40-50% of Basic for metro)
- Conveyance allowance: Rs. [Amount] per month (max Rs. 1,600 tax-exempt)
- Special allowance: Rs. [Amount] per month (fully taxable)
- Medical allowance: Rs. [Amount] per month (max Rs. 15,000 tax-exempt)
- Total CTC: Rs. [Amount] per annum

## Statutory deductions
- EPF applicable: [Yes / No] (mandatory for >20 employees)
- ESI applicable: [Yes / No] (mandatory for >10 employees earning ≤Rs. 21,000)
- Professional tax: [State-specific amount]
- TDS: [As applicable per income tax slab]

## Employment terms
- Probation period: [N] months
- Notice period: [N] months (during probation) / [N] months (confirmed)
- Working hours: [9:00 AM to 6:00 PM / etc.]
- Weekly off: [Sunday / Saturday-Sunday]
- Leave: [N] earned leave + [N] sick leave + [N] casual leave per year
- Non-compete: [N] months post-employment (Section 27 reasonableness)

## POSH (for employment-posh)
- POSH policy adopted: [Yes / No]
- Internal Committee constituted: [Yes / No]
- Presiding officer: [Name, designation]
- External member: [Name, organisation]
- IC employee members: [Names]

## Arbitration
- Seat: [Mumbai / Bengaluru / Delhi / Chennai]
EOF
```

## Case-type selection

| You need | Use skill |
|---|---|
| Employment contract for a new hire | `employment-standard` |
| Offer letter with salary structure | `employment-offer` |
| POSH Policy + IC constitution | `employment-posh` |
| Full HR compliance pack | All three (recommended order: offer → contract → POSH) |

## Output files

| File | Description |
|---|---|
| `Employment-Contract-<Company>.docx` | Main employment contract |
| `Offer-Letter-<Company>.docx` | Appointment / offer letter |
| `Salary-Structure-Annexure.docx` | CTC breakdown with statutory deductions |
| `POSH-Policy-<Company>.docx` | POSH Act 2013 compliant policy |
| `IC-Constitution-Memo.docx` | Internal Committee appointment memo |
| `POSH-Annual-Report-Stub.docx` | Section 21 annual report template |
| `HR-Policy-Manual.docx` | Leave, attendance, code of conduct |
| `Employee-Data-Notice.docx` | DPDP Act 2023 Data Fiduciary notice |
| `EPF-ESI-Checklist.md` | Registration and compliance checklist |
| `Stamp-Duty-Cover-Note.md` | 4-state stamp duty computation |
| `opposing-notes.md` | Overseer hardening notes |

## Limitations (v0.1)

- 4 states only for Shops & Establishments and stamp duty
- Standing Orders stub only (not full Standing Orders for >100 employees)
- No industry-specific awards (IT/ITES, manufacturing, etc.) — generic only
- No work-from-home policy (v0.2)
- No freelancer / consultant agreement (v0.2)
- No ESOP grant letter (covered by sibling Plugin 1 vesting + future ESOP plugin)
- DPDP Act 2023 employee notice only (not full privacy policy — covered by dpdp-overlay agent in shell)
- POSH policy in English only (v0.2: Hindi, Marathi, Tamil, Kannada translations)
