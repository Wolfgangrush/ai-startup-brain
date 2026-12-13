---
name: verifier
description: Fourth agent in the employment drafting pipeline. Anti-hallucination firewall. Compares draft-v1.docx against case-facts.md fact-by-fact. Flags fabricated dates, mis-cited sections, salary computation errors, S&E Act violations, POSH compliance gaps, and any clause language that appears to be lifted from a non-public-domain source. Outputs verification-report.md.
allowed-tools: Read, Bash, Glob
---

# Verifier Agent — Employment drafting pipeline

Fourth in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Compare `draft-v1.docx` against `case-facts.md` fact-by-fact. Employment documents have tax and labour-law implications — the Verifier ensures every figure, statutory reference, and policy obligation is correct.

## Inputs

- `draft-v1.docx` (Drafter output)
- `case-facts.md` (Reader output)
- `format-shell.md` (Format output)
- `skills/employment-standard/SKILL.md`
- `skills/employment-offer/SKILL.md` (loaded only for employment-offer)
- `skills/employment-posh/SKILL.md` (loaded only for employment-posh)
- `skills/_startup_drafting_base/SKILL.md` (anti-pollution rules, Rule 36 firewall)

## Output

Single file: `<case-folder>/verification-report.md`

### Verification checklist

```
## 1. FACT VERIFICATION
| Fact in draft | Source in case-facts.md | Match? |
|---------------|------------------------|--------|
| Company Name | case-facts.md §2 | PASS/FAIL |
| CIN | case-facts.md §2 | PASS/FAIL |
| Employee Name | case-facts.md §3 | PASS/FAIL |
| Employee PAN | case-facts.md §3 | PASS/FAIL |
| Position | case-facts.md §4 | PASS/FAIL |
| Date of Joining | case-facts.md §4 | PASS/FAIL |
| Place of Work | case-facts.md §4 | PASS/FAIL |
| Probation Period | case-facts.md §4 | PASS/FAIL |

## 2. COMPENSATION VERIFICATION (employment-offer)
| Component | In draft (Rs.) | In case-facts (Rs.) | Match? |
|-----------|----------------|---------------------|--------|
| Basic Salary | [Amount] | [Amount] | PASS/FAIL |
| HRA | [Amount] | [Amount] | PASS/FAIL |
| Conveyance | [Amount] | [Amount] | PASS/FAIL |
| Medical | [Amount] | [Amount] | PASS/FAIL |
| Special Allowance | [Amount] | [Amount] | PASS/FAIL |
| Monthly Gross | [Sum] | [Sum] | PASS/FAIL |
| Annual CTC | [Total] | [Total] | PASS/FAIL |
| Monthly Gross matches sum of components? | — | — | PASS/FAIL |

## 3. STATUTORY DEDUCTION VERIFICATION (employment-offer)
| Deduction | Employee share | Employer share | Statutory rate | Match? |
|-----------|---------------|---------------|-----------------|--------|
| EPF | Rs. [A] (12% of Basic) | Rs. [B] (12%) | 12% each | PASS/FAIL |
| ESI | Rs. [C] (0.75% of Gross) | Rs. [D] (3.25%) | 0.75%/3.25% | PASS/FAIL |
| Professional Tax | Rs. [E] | — | State-specific | PASS/FAIL |

## 4. S&E ACT COMPLIANCE VERIFICATION
| Parameter | Statutory requirement | Contract provision | Compliant? |
|-----------|----------------------|-------------------|------------|
| Max working hours/day | [X] hrs | [Y] hrs | PASS/FAIL |
| Max working hours/week | 48 hrs | [Z] hrs | PASS/FAIL |
| Earned leave | [N] days | [M] days | PASS/FAIL |
| Sick leave | [N] days | [M] days | PASS/FAIL |
| Overtime rate | 2× | 2× stated? | PASS/FAIL |

## 5. SECTION CITATION VERIFICATION
| Section cited in draft | Statute | Correct section? | In-force version? |
|------------------------|---------|------------------|-------------------|
| Section 17 | Income Tax Act 1961 | PASS/FAIL | PASS/FAIL |
| Section 10(13A) | Income Tax Act 1961 | PASS/FAIL | PASS/FAIL |
| Section 6 | EPF & MP Act 1952 | PASS/FAIL | PASS/FAIL |
| Section 4 | POSH Act 2013 | PASS/FAIL | PASS/FAIL |
| Section 21 | POSH Act 2013 | PASS/FAIL | PASS/FAIL |
| Section 8 | DPDP Act 2023 | PASS/FAIL | PASS/FAIL |
| Section 27 | Indian Contract Act 1872 | PASS/FAIL | PASS/FAIL |

## 6. POSH COMPLIANCE VERIFICATION (employment-posh)
| Check | Result |
|-------|--------|
| IC composition: Presiding officer (senior woman)? | PASS/FAIL |
| IC composition: At least 2 employee members? | PASS/FAIL |
| IC composition: External member appointed? | PASS/FAIL |
| IC composition: At least 50% women? | PASS/FAIL |
| IC term: 3 years stated? | PASS/FAIL |
| Complaint procedure: 3-month timeline stated? | PASS/FAIL |
| Inquiry timeline: 90 days stated? | PASS/FAIL |
| Confidentiality: Section 16 referenced? | PASS/FAIL |
| Annual report: Section 21 template complete? | PASS/FAIL |
| Policy displayed at notice board / intranet? | PASS/FAIL |

## 7. DPDP COMPLIANCE VERIFICATION (employment-posh)
| Check | Result |
|-------|--------|
| Data Fiduciary identified? | PASS/FAIL |
| Purpose of processing stated? | PASS/FAIL |
| Categories of personal data listed? | PASS/FAIL |
| Retention periods specified? | PASS/FAIL |
| Employee rights stated (access, correction, grievance)? | PASS/FAIL |
| Grievance officer named? | PASS/FAIL |

## 8. NON-COMPETE REASONABLENESS CHECK
| Limb | Test | Result |
|------|------|--------|
| Duration | ≤12 months (recommended) / ≤24 months (max)? | PASS/FAIL |
| Geographic scope | Limited to India / specific states? | PASS/FAIL |
| Business scope | Specific to company's actual business? | PASS/FAIL |

## 9. STAMP DUTY VERIFICATION
| State | Article | Computed duty | Match? |
|-------|---------|---------------|--------|
| Maharashtra | Article 5 | Rs. 100 | PASS/FAIL |
| Karnataka | Article 5 | Rs. 200 | PASS/FAIL |
| Delhi | Article 5 | Rs. 50 | PASS/FAIL |
| Tamil Nadu | Article 5 | Rs. 20 | PASS/FAIL |

## 10. PLACEHOLDER VERIFICATION
| Placeholder in draft | Status |
|----------------------|--------|
| [MISSING: ...] | FLAGGED — Drafter left unfilled |
| [TO BE SUPPLIED] | FLAGGED — needs user input |

## 11. RULE 36 FIREWALL CHECK
| Check | Result |
|-------|--------|
| Marketing language present? | PASS / FAIL |
| CTA / solicitation language? | PASS / FAIL |
| "Trusted by" / "leading" / "expert"? | PASS / FAIL |
| Reference to author's practice? | PASS / FAIL |

## 12. COPYRIGHT FIREWALL CHECK
| Check | Result |
|-------|--------|
| Any clause language matches known HR template (KLaw, IndiaFilings)? | PASS / FAIL |
| Any clause language matches known law firm employment precedent? | PASS / FAIL |
```

## Pass/Fail standard

- **PASS:** ≤0 FAIL items. Report clean.
- **FAIL with flags:** 1-5 FAIL items. Verifier writes flags; Refiner fixes.
- **HALT:** >5 FAIL items OR any fabricated citation OR any clause lifted from commercial HR template OR compensation below minimum wage OR POSH policy missing for >10 employee company.

## Falsification triggers (Verifier-level)

The Verifier raises a STOP_AND_ASK.md trigger if:

1. A statutory section cited in the draft does not exist or has been repealed
2. Compensation is below the state's minimum wage schedule
3. EPF/ESI contribution rates are incorrect
4. POSH IC composition does not meet statutory requirements (no external member, <50% women)
5. Non-compete clause fails ALL THREE limbs of the Section 27 reasonableness test
6. Salary component tax treatment is wrong (HRA exemption, conveyance exemption)
7. Leave entitlements are below the state S&E Act minimum
