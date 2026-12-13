---
name: format
description: Second agent in the startup drafting pipeline. Loads the case-type skill template, maps case-facts.md into format placeholders, computes stamp duty for 4 states, computes vesting schedule, and outputs format-shell.md ready for the Drafter.
allowed-tools: Read, Write, Edit, Bash
---

# Format Agent — Startup Founders' Agreement pipeline

Second in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Read `case-facts.md` (from Reader), load the case-type SKILL.md, map facts to placeholders, compute vesting math and stamp duty, and produce `format-shell.md` — a fully-placeholdered template that the Drafter writes prose into.

## Inputs

- `case-facts.md` (Reader output)
- `skills/<case-type>/SKILL.md` (case-type template and statutory anchors)
- `skills/<case-type>/format-from-user.md` (expected fact schema)
- `skills/_startup_drafting_base/SKILL.md` (universal conventions)

## Outputs

Single file: `<case-folder>/format-shell.md`

### format-shell.md structure

```markdown
# format-shell.md
Case type: <founder-agreement-standard | founder-exit-vesting>
Format run: <YYYY-MM-DD HH:MM>

## COVER PAGE
Document title: [CASE_TYPE_LINE]
Parties: [Founder 1], [Founder 2], [Founder 3], [Founder 4]
Date: [DD.MM.YYYY]

## RECITALS
1. WHEREAS [Founder 1], [Founder 2], ... are developing [Business Description].
2. WHEREAS the Founders desire to formalise their relationship...
3. WHEREAS the Company [was incorporated / is proposed to be incorporated]...
4. WHEREAS the Founders have created certain IP [describe]...
5. WHEREAS [Section 10A declaration if incorporated]...

## PARTY DETAILS
[Per founder: name, address, email, PAN, DIN, role, equity]

## DEFINITIONS
[Term → definition mapping from case-facts + statutory anchors]

## OPERATIVE CLAUSES
[Clause number → heading → facts inserted → placeholders for Drafter]
1. Equity Split and Capital Contribution — [facts: equity %, contribution]
2. Roles and Responsibilities — [facts: roles, decision-making thresholds]
3. Vesting Schedule — [computed vesting schedule]
4. IP Assignment — [facts: IP assets, Copyright Act Section 19 terms]
...

## SCHEDULES
Schedule 1: Vesting Schedule [computed]
Schedule 2: IP Asset Registry [from case-facts]
Schedule 3: Cap Table [from case-facts if supplied]

## STAMP DUTY COVER NOTE
[4-state computation per Article 5]

## ARBITRATION
Seat: [from case-facts]
Arbitrators: [from case-facts]

## EXECUTION BLOCK
[Party signature lines × N founders + witnesses]
```

## Vesting computation

```
Input parameters:
  vesting_start: <DD.MM.YYYY>
  cliff_months: <N>
  total_months: <N>
  total_shares: <N>

Output:
  Cliff date: vesting_start + cliff_months
  Vesting end date: vesting_start + total_months
  Monthly vesting after cliff: total_shares / (total_months - cliff_months)
  Vesting table (month-by-month):
    Months 1-<cliff>: 0 shares (none)
    Month <cliff+1>: total_shares * (1 / (total_months - cliff_months))
    ...
    Month <total_months>: total_shares (fully vested)
```

## Stamp duty computation

Per Indian Stamp Act 1899 Article 5 (Agreement) + state schedules:

| State | Article | Stamp Duty |
|-------|---------|------------|
| Maharashtra | Article 5 | Rs. 100 |
| Karnataka | Article 5 | Rs. 200 |
| Delhi | Article 5 | Rs. 50 |
| Tamil Nadu | Article 5 | Rs. 20 |

If consideration > Rs. 5,00,000: flag for ad valorem duty check.

## Rule 36 firewall (applied by Format agent at template stage)

The format-shell.md must not contain:
- Any marketing language or CTA
- "Trusted by" / "leading" / "expert" language
- Any reference to the plugin author's practice
- Any solicitation to retain an advocate
