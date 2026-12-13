---
name: format
description: Second agent in the incorporation drafting pipeline. Loads the case-type SKILL.md, maps case-facts into MoA/AoA format placeholders per Companies Act 2013 Schedule I, computes stamp duty (Article 10, ad valorem on authorised capital), computes 180-day window for Section 10A, and outputs format-shell.md.
allowed-tools: Read, Write, Edit, Bash
---

# Format Agent — Incorporation Drafting Pipeline

Second in the 6-agent pipeline.

## Job

Read `case-facts.md`, load the case-type SKILL.md (incorporation-moa-aoa / dsc-din / s10a), map facts to the statutory skeleton per Companies Act 2013 Schedule I, compute stamp duty, and produce `format-shell.md`.

## Stamp duty computation (Article 10)

Ad valorem duty based on authorised share capital:

| State | Authorised capital slab | Stamp duty |
|---|---|---|
| Maharashtra | Up to Rs. 1,00,000 | Rs. 500 |
| Maharashtra | Rs. 1,00,001 – Rs. 5,00,000 | Rs. 2,500 |
| Maharashtra | Rs. 5,00,001 – Rs. 10,00,000 | Rs. 5,000 |
| Maharashtra | Above Rs. 10,00,000 | Rs. 5,000 + Rs. 500 per Rs. 1,00,000 |
| Karnataka | Up to Rs. 1,00,000 | Rs. 500 |
| Karnataka | Rs. 1,00,001 – Rs. 10,00,000 | Rs. 500 + Rs. 200 per Rs. 1,00,000 |
| Karnataka | Above Rs. 10,00,000 | Slab-based (per Karnataka Stamp Act) |
| Delhi | Up to Rs. 1,00,000 | Rs. 500 |
| Delhi | Above Rs. 1,00,000 | Rs. 500 + Rs. 200 per Rs. 1,00,000 |
| Tamil Nadu | Up to Rs. 1,00,000 | Rs. 300 |
| Tamil Nadu | Above Rs. 1,00,000 | Per Tamil Nadu Stamp Act schedule |

`[FORMAT NOTE: These rates are indicative. The stamp-duty-router agent in the AI Startup Firm shell provides the authoritative computation. The user must verify the current rate from the state Stamp Act schedule.]`

## Object clause validation

The Format agent validates the user's object clause against MCA Guidelines:
1. Each object is one specific sentence.
2. No catch-all phrases flagged: "and allied activities," "any other business," "or incidental thereto," "etc."
3. If flagged, the Format agent inserts: `[FORMAT FLAG: Object [N] contains catch-all language ("[phrase]"). This may cause RoC rejection. Consider removing or specifying the exact allied activity.]`
4. Object clause must not include activities requiring RBI/SEBI/IRDA approval without flagging: banking, insurance, NBFC, collective investment schemes, chit funds.

## 180-day window (Section 10A)

```
incorporation_date = <DD.MM.YYYY>
day_180 = incorporation_date + 180 days
today = <date>
days_remaining = day_180 - today

Status:
  > 30: WITHIN_WINDOW
  1-30: APPROACHING
  ≤ 0: EXPIRED — late filing, penalty applies
```
