---
name: founder-exit-vesting
description: Draft co-founder exit documentation for an Indian startup. Covers voluntary and involuntary exit, vesting acceleration/cancellation, sweat equity treatment (Companies Act 2013 Section 56), perquisite tax advisory (Income Tax Act 1961 Section 17(2)(vi)), share transfer (Form SH-4 stub), and release. Produces .docx with Stamp Duty Cover Note. Auto-fires on "draft founder exit" or "founder exit vesting" or "co-founder departure".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Co-founder Exit + Vesting — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md`

## Case-type metadata

```yaml
case_type_line: CO-FOUNDER EXIT DEED
case_short_code: FX-EXIT
statutory_anchors:
  - Companies Act 2013 (Section 56 — sweat equity shares)
  - Companies (Share Capital and Debentures) Rules 2014 (Rule 8 — sweat equity)
  - Income Tax Act 1961 (Section 17(2)(vi) — perquisite tax on ESOP/shares)
  - Income Tax Act 1961 (Section 56(2)(x) — receipt of shares below FMV)
  - Indian Contract Act 1872
  - Indian Stamp Act 1899 (Article 5 + state schedules)
jurisdiction: India
state_coverage: [Maharashtra, Karnataka, Delhi, Tamil Nadu]
```

## Case-type specifics

This skill handles a co-founder leaving the company. It is one of the most consequential moments in a startup's life — mishandled, it creates cap table defects that surface in due diligence. The output is not merely an "exit letter" but a bundle: Exit Deed, Share Transfer documentation, Vesting Computation, Tax Advisory, Board Resolution stub, and Release.

### Leaver classification

The skill asks the user to classify the departure. The classification determines share treatment:

| Classification | Definition | Vested shares | Unvested shares |
|---|---|---|---|
| **Good Leaver** | Voluntary resignation with notice, death, permanent disability, retirement at or after normal retirement age | Retained by founder (or estate) at FMV | Cancelled and returned to company / ESOP pool |
| **Bad Leaver** | Removal for cause (fraud, gross misconduct, breach of fiduciary duty, conviction for offence involving moral turpitude), resignation to join a competitor in violation of non-compete | Transferred to remaining founders at lower of cost or FMV (or nominal value per SHA) | Cancelled without compensation |
| **Intermediate Leaver** (optional) | Resignation without cause but before cliff | Vested shares: case-by-case determination | Cancelled |

If the founders' agreement or SHA defines different leaver categories, those definitions control. The skill defaults to the above if no agreement provision is supplied.

### Section-by-section overrides

| # | Section | Exit Deed specifics |
|---|---|---|
| 1 | Cover Page | "CO-FOUNDER EXIT DEED" centred. Departing founder and continuing founders listed. |
| 3 | Party Details | Departing Founder + Continuing Founders + Company (if incorporated). |
| 4 | Recitals | (1) Founders' Agreement dated [DD.MM.YYYY], (2) founder's equity holding, (3) founder's departure effective [DD.MM.YYYY], (4) leaver classification, (5) vesting schedule status at departure date. |
| 6 | Operative Clauses | See below. |
| 7 | Schedules | Schedule 1: Vesting Computation. Schedule 2: Share Transfer Form SH-4. Schedule 3: Tax Advisory. |

### Operative clauses

| Clause | Heading | What it covers |
|---|---|---|
| 1 | Departure and Effective Date | Effective date of exit. Resignation from all offices (director, officer, authorised signatory). |
| 2 | Leaver Classification | Classification (Good/Bad/Intermediate) with factual basis. Cross-ref to Founders' Agreement leaver definitions. |
| 3 | Vesting Schedule Status | Shares held: vested [X], unvested [Y], total [Z]. Vesting schedule completed to [date]. Cliff met? [Yes/No]. |
| 4 | Treatment of Vested Shares | Good Leaver: retained. Bad Leaver: transferred to continuing founders at FMV/cost/nominal value. Payment terms and timeline. |
| 5 | Treatment of Unvested Shares | Cancelled and returned to company / ESOP pool. No consideration payable. Board resolution to cancel. |
| 6 | Share Transfer | Transfer mechanics. SH-4 form. Stamp duty on transfer (4-state). Continuing founders' right of first refusal. |
| 7 | Sweat Equity Treatment (Section 56) | If shares were issued as sweat equity under Section 56 of the Companies Act 2013: (a) valuation report at time of issue, (b) lock-in period (3 years from date of allotment per Rule 8(5) of Companies (Share Capital and Debentures) Rules 2014), (c) whether lock-in has expired, (d) treatment of locked-in shares on exit. |
| 8 | Tax Advisory (Section 17(2)(vi) + Section 56(2)(x)) | Perquisite tax under Section 17(2)(vi) if shares were allotted at less than FMV. Receipt of shares below FMV under Section 56(2)(x) of the Income Tax Act 1961. FMV computation date (date of allotment vs. date of exit). TDS obligation of the company. Advisory: founder and company should obtain independent tax advice. |
| 9 | Release and Waiver | Mutual release of claims arising from or relating to the Founders' Agreement and the founder's relationship with the company (except: (a) continuing IP assignment, (b) continuing confidentiality, (c) continuing non-compete if applicable). |
| 10 | Confidentiality | Continues per Founders' Agreement. |
| 11 | Non-Compete (if applicable) | Confirms whether non-compete survives exit. Reasonableness re-tested per Section 27 of the Indian Contract Act 1872. |
| 12 | IP Assignment Confirmation | Confirms all IP created by departing founder has been assigned to company. Schedule of IP with assignment dates. |
| 13 | Dispute Resolution | Arbitration per Founders' Agreement / Arbitration Act 1996. |
| 14 | Execution | Departing founder, continuing founders, company (by director), witnesses. |

### Sweat equity lock-in verification (Section 56 + Rule 8)

The Drafter checks:

1. Were the departing founder's shares issued as sweat equity under Section 56?
2. If yes: date of allotment? Lock-in period = 3 years from date of allotment per Rule 8(5).
3. Has the lock-in expired as of the exit date?
4. If lock-in has NOT expired: the shares cannot be transferred. The Drafter flags this as a blocker:

> `[DRAFTER NOTE: BLOCKER. The departing founder holds [X] sweat equity shares allotted on [DD.MM.YYYY]. Under Rule 8(5) of the Companies (Share Capital and Debentures) Rules 2014, sweat equity shares are subject to a lock-in period of 3 years from the date of allotment. As of the proposed exit date [DD.MM.YYYY], the lock-in has not expired. These shares cannot be transferred until [DD.MM.YYYY]. The exit deed can be executed but the share transfer cannot be completed until lock-in expiry.]`

### Vesting computation

The Format agent computes:

```
Total vesting period: [N] months from [Start Date]
Cliff period: [M] months (standard: 12)
Monthly vesting after cliff: 1/(N-M) of total shares per month
Vesting start date: [DD.MM.YYYY]
Exit date: [DD.MM.YYYY]
Months elapsed: [X]
Vested months: max(0, X - M) [only if X > M, capped at N-M]
Vested shares: total_shares * (vested_months / (N-M))
```

---

## Falsification triggers

1. **Companies Act Section 56 amendment** → re-validate sweat equity logic
2. **Rule 8(5) lock-in period change** → re-validate transfer blocker logic
3. **Income Tax Act Section 17(2)(vi) amendment** → re-validate perquisite tax treatment
4. **Income Tax Act Section 56(2)(x) FMV computation change** → re-validate tax advisory
5. **Stamp Act schedule change** in any of 4 states → flag + re-compute (Article 5 for Agreement, Article 62 for Share Transfer)
6. **Arbitration Act amendment** → re-validate dispute resolution clause
