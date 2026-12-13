# USAGE.md — startup-india-incorporation-drafting

## Quick start

```bash
# 1. Create a case folder
mkdir ~/incorporation-acme/
cd ~/incorporation-acme/

# 2. Create your facts file
cat > facts.md << 'EOF'
# Incorporation Facts — Acme Tech Pvt Ltd

## Proposed Company
- First preference name: ACME TECH PRIVATE LIMITED
- Alternative 1: ACME TECHNOLOGIES PRIVATE LIMITED
- Alternative 2: ACME TECH SOLUTIONS PRIVATE LIMITED
- Registered office address: [Full address, city, state, PIN]
- Registered office state: Karnataka
- Authorised share capital: Rs. 10,00,000 (10,000 equity shares of Rs. 100 each)

## Main Objects
The Company's main objects are:
1. To develop, market, and sell software-as-a-service analytics platforms
2. To provide data analytics and business intelligence consulting services
3. To engage in research and development of machine learning algorithms

## First Subscribers
1. [Name] — [Address] — [PAN] — [Shares taken: e.g. 4,000]
2. [Name] — [Address] — [PAN] — [Shares taken: e.g. 3,500]

## First Directors
1. [Name] — [PAN] — [DIN if available] — [Residential address]
2. [Name] — [PAN] — [DIN if available] — [Residential address]

## Professional
- Name of CA/CS/Advocate assisting: [Name]
- Membership number: [Number]
- Email: [Email]
EOF

# 3. In Claude Code, type:
# "draft incorporation moa aoa in ~/incorporation-acme/"

# 4. Outputs in case folder:
# - MoA-Acme-Tech.docx
# - AoA-Acme-Tech.docx
# - DSC-DIN-Process-Guide.md
# - Stamp-Duty-Cover-Note.md
# - MCA21-Filing-Checklist.md
```

## Case folder structure

```
<case-folder>/
├── facts.md                       # Incorporation facts (required)
├── name-availability/             # RUN name approval or搜索结果 (optional)
├── identity-docs/                 # Scanned PAN, Aadhaar, address proof (referenced, not ingested)
└── existing-agreements/           # Any pre-incorporation agreements
```

## Case-type selection

| If you need | Use skill | Trigger phrase |
|---|---|---|
| MoA + AoA for private limited company | `incorporation-moa-aoa` | "draft incorporation moa aoa" |
| DSC + DIN process walkthrough | `incorporation-dsc-din` | "draft dsc din guide" |
| Section 10A declaration | `incorporation-s10a` | "draft section 10a declaration" |

## Stamp duty

The plugin computes stamp duty for 4 states on MoA and AoA. The applicable state is the registered office state. Article 10 of the Indian Stamp Act 1899 applies.

Ad valorem duty on authorised capital varies by state. The Format agent computes based on the authorised capital slab. The user must verify the current rate before purchasing stamp paper.

## Output files

| File | Description |
|---|---|
| `MoA-<Company>.docx` | Memorandum of Association (all 6 clauses) |
| `AoA-<Company>.docx` | Articles of Association (Table F with customisations) |
| `DSC-DIN-Process-Guide.md` | Step-by-step MCA21 walkthrough for DSC and DIN |
| `First-Board-Resolution.docx` | Resolution stub for first board meeting |
| `INC-20A-Declaration.docx` | Section 10A commencement declaration stub |
| `Stamp-Duty-Cover-Note.md` | 4-state stamp duty computation |
| `MCA21-Filing-Checklist.md` | Filing checklist with INC-32 (SPICe+) form fields |
| `opposing-notes.md` | Overseer's RoC rejection risk notes |

## Limitations (v0.1)

- 4 states only for stamp duty. 24 states + UTs in v0.2.
- Private limited company only. OPC, LLP, Section 8 company in v0.2.
- SPICe+ form (INC-32) is referenced but not auto-filled. Auto-fill in v0.2.
- RUN (Reserve Unique Name) service is referenced. Full name availability check in v0.2.
- English only.
