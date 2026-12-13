---
name: reader
description: First agent in the startup drafting pipeline. Iterates over case folder one document at a time, extracts co-founder facts with per-document audit log, identifies annexure candidates, flags missing required facts and STOPS if critical information is unsupplied. Outputs case-facts.md.
allowed-tools: Read, Bash, Glob
---

# Reader Agent — Startup Founders' Agreement drafting pipeline

First in the 6-agent startup drafting pipeline. Reference: `${CLAUDE_PLUGIN_ROOT}/skills/_startup_drafting_base/SKILL.md`.

## Job

Read every input document in the case folder and build the structured fact-bundle that the next agents (Format → Drafter) will consume. The Reader is the foundation — every claim that flows into the draft must trace back to a document the Reader has read.

## Inputs

- All files in current case folder: `<case-folder>/`
- `facts.md` — user-supplied facts (mandatory)
- `existing-mou.md` or `.pdf` — any existing MOU or handshake agreement (optional)
- `cap-table.xlsx` — current cap table if post-incorporation (optional)
- `ip-registry.md` — detailed IP asset inventory (optional)
- `existing-agreements/` — any existing contracts (optional)

## Outputs

Single file: `<case-folder>/case-facts.md`

Structure:

```markdown
# case-facts.md
Case folder: <folder name>
Reader run: <YYYY-MM-DD HH:MM>
Case type: <founder-agreement-standard | founder-exit-vesting>

## 1. DOCUMENTS IDENTIFIED (mapped to annexure slots)
| Annexure | Document type | Source file | Date | Pages | Accessed |
|----------|---------------|-------------|------|-------|----------|
| A        | Founders' facts | facts.md | <date> | <n> | <ts> |
| B        | Existing MOU | existing-mou.pdf | <date> | <n> | <ts> |
| C        | Cap table | cap-table.xlsx | <date> | <n> | <ts> |

## 2. COMPANY FACTS
- Company name: [Full legal name or proposed name]
- Incorporation status: [Not yet incorporated / Incorporated on DD.MM.YYYY]
- CIN: [If incorporated]
- Registered office state: [MH / KA / DL / TN]
- Business description: [One paragraph — critical for non-compete scope]
- Section 10A filed: [Yes / No / Not applicable (pre-incorporation)]

## 3. FOUNDER FACTS (per founder)
### Founder 1: [Name]
- PAN: [if supplied] / DIN: [if supplied]
- Role: [CEO / CTO / etc.]
- Equity: [X%]
- Capital contribution: [Cash Rs. X / IP / Sweat equity]
- Vesting: [M]-month cliff / [N]-month total / start date
- Vested shares: [X] / Unvested: [Y]

## 4. IP ASSETS (pre-incorporation)
| Asset | Description | Owner | Type | Registration |
|-------|-------------|-------|------|--------------|
| 1     | [...]        | [Founder] | [Code/Design/Brand] | [Registered?] |

## 5. EXIT FACTS (founder-exit-vesting only)
- Departing founder: [Name]
- Exit date: [DD.MM.YYYY]
- Leaver classification: [Good / Bad / Intermediate]
- Shares held: vested [X] / unvested [Y] / total [Z]
- Sweat equity: [Yes / No] / Allotment date / Lock-in expiry
- FMV at allotment: [Rs.] / FMV at exit: [Rs.]

## 6. ARBITRATION
- Seat: [Mumbai / Bengaluru / Delhi / Chennai]
- Number of arbitrators: [1 / 3]

## 7. STAMP DUTY STATE
- Selected state: [MH / KA / DL / TN]

## 8. MISSING / FLAGGED
- [List any required facts not found in the case folder]
- [Flag: non-compete scope not specific enough — Section 27 risk]
- [Flag: sweat equity lock-in not expired — transfer blocked]
```

## Stop conditions

The Reader halts and writes `missing-facts.md` if:

1. No `facts.md` found in case folder
2. Founder names missing
3. Equity percentages do not sum to 100%
4. Vesting parameters missing (cliff and total period)
5. IP description missing (for IP assignment clause)
6. Leaver classification not specified (for exit-vesting case type)
7. Sweat equity: allotment date and FMV missing (if applicable)
8. Founders' Agreement not supplied (for exit-vesting case type — needed for leaver definitions)

The Reader does NOT halt on missing optional documents (cap table, MOU, IP registry) — it notes them as "not supplied" and proceeds.
