# USAGE.md — startup-india-founders-agreement-drafting

## Quick start

```bash
# 1. Create a case folder
mkdir ~/founders-agreement-acme/
cd ~/founders-agreement-acme/

# 2. Create your facts file
cat > facts.md << 'EOF'
# Founders' Agreement — Acme Tech Pvt Ltd (Proposed)

## Founders
1. [Founder 1 Name] — 40% equity — CEO — vesting: 4 years, 1-year cliff
2. [Founder 2 Name] — 35% equity — CTO — vesting: 4 years, 1-year cliff
3. [Founder 3 Name] — 25% equity — COO — vesting: 4 years, 1-year cliff

## Company
- Proposed name: Acme Tech Private Limited
- Registered office state: Karnataka
- Business: SaaS analytics platform for Indian MSMEs

## IP
- Pre-incorporation IP: analytics engine codebase (Founder 2, personal repo)
- Post-incorporation IP: all code, designs, documentation created for the company

## Special clauses
- Arbitration seat: Bengaluru
- Non-compete: 12 months post-exit, SaaS analytics for MSMEs in India
- Decision-making: unanimous for equity issuance, majority for operations
EOF

# 3. In Claude Code, type:
# "draft founders agreement standard in ~/founders-agreement-acme/"

# 4. The 6-agent pipeline runs. Output lands in the case folder:
# - Founders-Agreement-Acme-Tech.docx
# - IP-Assignment-Deed.docx
# - Vesting-Schedule.xlsx stub
# - Stamp-Duty-Cover-Note.md
```

## Case folder structure

The Reader expects:

```
<case-folder>/
├── facts.md              # Co-founder facts (required)
├── existing-agreements/  # Any existing term sheets or MOUs (optional)
├── cap-table.xlsx        # Current cap table if incorporated (optional)
└── ip-registry.md        # IP asset inventory (optional, recommended)
```

## Case-type selection

| If you need | Use skill | Trigger phrase |
|---|---|---|
| Full founders' agreement with equity, vesting, IP, arbitration | `founder-agreement-standard` | "draft founders agreement standard" |
| Co-founder exit documentation only | `founder-exit-vesting` | "draft founder exit vesting" |

## Stamp duty

The plugin computes stamp duty for 4 states. At draft time, specify the state where the agreement will be executed:

- Maharashtra — Article 5, Rs. 100
- Karnataka — Article 5, Rs. 200
- Delhi — Article 5, Rs. 50
- Tamil Nadu — Article 5, Rs. 20

If the agreement value exceeds Rs. 500,000, Article 5 may not apply — check the state schedule for ad valorem duty.

## Output files

| File | Description |
|---|---|
| `Founders-Agreement-<Company>.docx` | Main agreement with all clauses |
| `IP-Assignment-Deed.docx` | Standalone IP assignment for pre-incorporation IP |
| `Vesting-Schedule.xlsx` | Vesting timeline with cliff and acceleration triggers |
| `Stamp-Duty-Cover-Note.md` | 4-state stamp duty computation |
| `opposing-notes.md` | Overseer's hardening notes for founder's lawyer |

## Limitations (v0.1)

- 4 states only for stamp duty. 24 states + UTs in v0.2.
- Maximum 4 co-founders. Multi-founder structures (>4) in v0.2.
- Private limited company only. LLP and Section 8 company in v0.2.
- No foreign-founder FEMA overlay (use the iSAFE plugin for foreign investment).
- English only. Hindi contract language in v0.2.
