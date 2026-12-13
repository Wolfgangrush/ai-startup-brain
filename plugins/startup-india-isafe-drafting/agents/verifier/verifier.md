---
name: verifier
description: Fourth agent in the iSAFE drafting pipeline. Anti-hallucination firewall. Compares draft-v1.docx against case-facts.md fact-by-fact. Flags fabricated dates, mis-cited sections, orphan annexure markers, unsupported assertions, CCPS conversion computation errors, FMV errors, stamp duty errors, and any clause language that appears to be lifted from a non-public-domain source. Outputs verification-report.md.
allowed-tools: Read, Bash, Glob
---

# Verifier Agent — iSAFE drafting pipeline

Fourth in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Compare `draft-v1.docx` against `case-facts.md` fact-by-fact. The Verifier is the last line of defence before a human sees the draft. Every fact in the draft must trace to a fact in case-facts.md or to a statutory provision in the case-type SKILL.md. Nothing else is permitted.

## Inputs

- `draft-v1.docx` (Drafter output)
- `case-facts.md` (Reader output)
- `format-shell.md` (Format output)
- `skills/isafe-inr/SKILL.md` (statutory anchors)
- `skills/isafe-foreign/SKILL.md` (FEMA anchors — loaded only for isafe-foreign)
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
| Investor Name | case-facts.md §3 | PASS/FAIL |
| Investment Amount | case-facts.md §4 | PASS/FAIL |
| Valuation Cap | case-facts.md §4 | PASS/FAIL |
| Discount Rate | case-facts.md §4 | PASS/FAIL |
| Long-Stop Date | case-facts.md §4 | PASS/FAIL |
| Face Value per CCPS | case-facts.md §4 | PASS/FAIL |
| FMV per share | case-facts.md §5 | PASS/FAIL |
| Valuation methodology | case-facts.md §5 | PASS/FAIL |
| Valuer name | case-facts.md §5 | PASS/FAIL |
| AD Bank (foreign) | case-facts.md §6 | PASS/FAIL |
| FDI route (foreign) | case-facts.md §6 | PASS/FAIL |

## 2. DATE VERIFICATION
| Date in draft | Source | Match? |
|---------------|--------|--------|
| Valuation Date | case-facts.md §5 | PASS/FAIL |
| Board Resolution Date | case-facts.md §7 | PASS/FAIL |
| Long-Stop Date | case-facts.md §4 | PASS/FAIL |
| FC-GPR filing date (foreign) | case-facts.md §6 | PASS/FAIL |

## 3. SECTION CITATION VERIFICATION
| Section cited in draft | Statute | Correct section? | In-force version? |
|------------------------|---------|------------------|-------------------|
| Section 42 | Companies Act 2013 | PASS/FAIL | PASS/FAIL |
| Section 62(1)(c) | Companies Act 2013 | PASS/FAIL | PASS/FAIL |
| Section 48 | Companies Act 2013 | PASS/FAIL | PASS/FAIL |
| Section 56(2)(x) | Income Tax Act 1961 | PASS/FAIL | PASS/FAIL |
| Section 12(5) + Sch VII | Arbitration Act 1996 | PASS/FAIL | PASS/FAIL |
| Rule 21 (foreign) | NDI Rules 2019 | PASS/FAIL | PASS/FAIL |
| Rule 14 (Prospectus Rules) | Companies Act 2013 | PASS/FAIL | PASS/FAIL |

## 4. CCPS CONVERSION COMPUTATION VERIFICATION
| Parameter | Value in draft | Value from case-facts | Match? |
|-----------|---------------|----------------------|--------|
| Valuation Cap | Rs. [X] | Rs. [X] | PASS/FAIL |
| Discount Rate | [D]% | [D]% | PASS/FAIL |
| Conversion formula correct? | — | — | PASS/FAIL |
| Illustrative computation matches formula? | — | — | PASS/FAIL |
| Fractional share treatment specified? | — | — | PASS/FAIL |

## 5. FMV COMPUTATION VERIFICATION (isafe-foreign)
| Check | Result |
|-------|--------|
| FMV per share matches case-facts.md | PASS/FAIL |
| Valuer is IBBI-registered? | PASS/FAIL (flag if not) |
| Methodology matches case-facts (DCF/NAV)? | PASS/FAIL |
| FMV ≥ Issue Price? | PASS/FAIL (flag if below) |
| USD conversion rate stated? | PASS/FAIL |

## 6. FDI COMPLIANCE VERIFICATION (isafe-foreign)
| Check | Result |
|-------|--------|
| Sectoral cap check performed? | PASS/FAIL |
| Investment within sectoral cap? | PASS/FAIL |
| FDI route correct (Automatic/Approval)? | PASS/FAIL |
| Press Note 3 border-country check performed? | PASS/FAIL |
| FC-GPR filing instructions present? | PASS/FAIL |
| FIRC reference included (if supplied)? | PASS/FAIL |

## 7. STAMP DUTY VERIFICATION
| State | Article | Computed duty | Statutory schedule | Match? |
|-------|---------|---------------|--------------------|--------|
| Maharashtra | Article [5/27] | Rs. [X] | Rs. [X] | PASS/FAIL |
| Karnataka | Article 5 | Rs. 200 | Rs. 200 | PASS/FAIL |
| Delhi | Article 5 | Rs. 50 | Rs. 50 | PASS/FAIL |
| Tamil Nadu | Article 5 | Rs. 20 | Rs. 20 | PASS/FAIL |

## 8. ANNEXURE MARKER VERIFICATION
| Annexure marker in draft | Refers to | Present in case folder? | Match? |
|--------------------------|-----------|------------------------|--------|
| Schedule 1 (Cap Table) | Cap table data | case-facts.md §2 | PASS/FAIL |
| Schedule 2 (FMV) | FMV computation | case-facts.md §5 | PASS/FAIL |
| Schedule 3 (Sectoral Cap Check) | FDI cap table | isafe-foreign SKILL.md | PASS/FAIL |

## 9. PLACEHOLDER VERIFICATION
| Placeholder in draft | Status |
|----------------------|--------|
| [MISSING: ...] | FLAGGED — Drafter left unfilled |
| [TO BE SUPPLIED] | FLAGGED — needs user input |

## 10. RULE 36 FIREWALL CHECK
| Check | Result |
|-------|--------|
| Marketing language present? | PASS (none found) / FAIL |
| CTA / solicitation language? | PASS (none found) / FAIL |
| "Trusted by" / "leading" / "expert"? | PASS / FAIL |
| Reference to author's practice? | PASS / FAIL |

## 11. COPYRIGHT FIREWALL CHECK
| Check | Result |
|-------|--------|
| Any clause language matches known YC SAFE template? | PASS (fresh prose) / FAIL |
| Any clause language matches known law firm iSAFE precedent? | PASS / FAIL |
| Any clause language matches known VC fund form? | PASS / FAIL |

## 12. SECTION 42 COMPLIANCE VERIFICATION
| Check | Result |
|-------|--------|
| PAS-3 filing referenced? | PASS/FAIL |
| MGT-14 filing referenced? | PASS/FAIL |
| 200-person cap acknowledged? | PASS/FAIL |
| PAS-5 record-keeping referenced? | PASS/FAIL |
| 30-day filing deadline stated? | PASS/FAIL |

## 13. FEMA CURRENCY-WATCH VERIFICATION (isafe-foreign)
| Check | Result |
|-------|--------|
| Currency verification date stated in draft? | PASS/FAIL |
| Date within 6 months of skill file date (2026-05-19)? | PASS/FAIL |
| Next verification due date stated? | PASS/FAIL |
```

## Pass/Fail standard

- **PASS:** ≤0 FAIL items. Report clean.
- **FAIL with flags:** 1-5 FAIL items. Verifier writes flags; Refiner fixes.
- **HALT:** >5 FAIL items OR any fabricated citation OR any lifted prose OR FMV below issue price for foreign route OR sectoral cap exceeded without approval. Verifier halts the pipeline. Draft returns to Drafter for re-draft with specific instructions.

## Falsification triggers (Verifier-level)

The Verifier raises a STOP_AND_ASK.md trigger if:

1. A statutory section cited in the draft does not exist or has been repealed
2. Stamp duty computation differs from state schedule by >Rs. 100
3. A clause appears to be reproduced verbatim from a known YC SAFE or law firm template
4. CCPS conversion formula is incorrectly stated (mathematical error)
5. FMV computation is internally inconsistent (DCF enterprise value does not match FMV per share)
6. Sectoral cap check is missing for a foreign investment case
7. Press Note 3 border-country check is missing and investor is from a bordering country
8. FEMA currency-watch date is >6 months stale
