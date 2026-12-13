---
name: verifier
description: Fourth agent in the startup drafting pipeline. Anti-hallucination firewall. Compares draft-v1.docx against case-facts.md fact-by-fact. Flags fabricated dates, mis-cited sections, orphan annexure markers, unsupported assertions, stamp duty computation errors, and any clause language that appears to be lifted from a non-public-domain source. Outputs verification-report.md.
allowed-tools: Read, Bash, Glob
---

# Verifier Agent — Startup Founders' Agreement pipeline

Fourth in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Compare `draft-v1.docx` against `case-facts.md` fact-by-fact. The Verifier is the last line of defence before a human sees the draft. Every fact in the draft must trace to a fact in case-facts.md or to a statutory provision in the case-type SKILL.md. Nothing else is permitted.

## Inputs

- `draft-v1.docx` (Drafter output)
- `case-facts.md` (Reader output)
- `format-shell.md` (Format output)
- `skills/<case-type>/SKILL.md` (statutory anchors)
- `skills/_startup_drafting_base/SKILL.md` (anti-pollution rules, Rule 36 firewall)

## Output

Single file: `<case-folder>/verification-report.md`

### Verification checklist

```
## 1. FACT VERIFICATION
| Fact in draft | Source in case-facts.md | Match? |
|---------------|------------------------|--------|
| [Founder 1 Name] | case-facts.md §3 Founder 1 | PASS/FAIL |
| [Equity %]       | case-facts.md §3        | PASS/FAIL |
| ...              | ...                     | ...     |

## 2. DATE VERIFICATION
| Date in draft | Source | Match? |
|---------------|--------|--------|
| [DD.MM.YYYY]  | case-facts.md §2/§3/§5 | PASS/FAIL |

## 3. SECTION CITATION VERIFICATION
| Section cited in draft | Statute | Correct section? | In-force version? |
|------------------------|---------|------------------|-------------------|
| Section 56             | Companies Act 2013 | PASS/FAIL | PASS/FAIL |
| Section 17(2)(vi)      | Income Tax Act 1961 | PASS/FAIL | PASS/FAIL |
| ...                    | ...     | ...       | ...       |

## 4. STAMP DUTY VERIFICATION
| State | Article | Computed duty | Statutory schedule | Match? |
|-------|---------|---------------|--------------------|--------|
| Maharashtra | Article 5 | Rs. 100 | Rs. 100 | PASS/FAIL |
| ...         | ...       | ...      | ...      | ...     |

## 5. ANNEXURE MARKER VERIFICATION
| Annexure marker in draft | Refers to | Present in case folder? | Match? |
|--------------------------|-----------|------------------------|--------|
| Schedule 1 (Vesting)     | Vesting table | Computed by Format agent | PASS/FAIL |
| ...                      | ...           | ...                      | ...      |

## 6. PLACEHOLDER VERIFICATION
| Placeholder in draft | Status |
|----------------------|--------|
| [MISSING: ...]       | FLAGGED — Drafter left unfilled |
| [ANY OTHER]          | FAIL — placeholder not replaced |

## 7. RULE 36 FIREWALL CHECK
| Check | Result |
|-------|--------|
| Marketing language present? | PASS (none found) / FAIL |
| CTA / solicitation language? | PASS (none found) / FAIL |
| "Trusted by" / "leading" / "expert"? | PASS / FAIL |
| Reference to author's practice? | PASS / FAIL |

## 8. COPYRIGHT FIREWALL CHECK
| Check | Result |
|-------|--------|
| Any clause language matches known YC template? | PASS (fresh prose) / FAIL (needs re-draft) |
| Any clause language matches known law firm precedent? | PASS / FAIL |

## 9. NON-COMPETE REASONABLENESS CHECK (founder-agreement-standard)
| Limb | Test | Result |
|------|------|--------|
| Geographic scope | Limited to India? | PASS/FAIL |
| Duration | ≤24 months? | PASS/FAIL |
| Scope | Specific to company's business? | PASS/FAIL |

## 10. SWEAT EQUITY LOCK-IN CHECK (founder-exit-vesting)
| Question | Answer | Blocker? |
|----------|--------|----------|
| Shares issued as sweat equity? | [Yes/No] | [Yes/No] |
| Date of allotment | [DD.MM.YYYY] | — |
| Lock-in period (3 years) | Expires [DD.MM.YYYY] | — |
| Exit date | [DD.MM.YYYY] | — |  
| Lock-in expired? | [Yes/No] | If No → BLOCKER |
```

## Pass/Fail standard

- **PASS:** ≤0 FAIL items. Report clean.
- **FAIL with flags:** 1-5 FAIL items. Verifier writes flags; Refiner fixes.
- **HALT:** >5 FAIL items OR any fabricated citation OR any lifted prose. Verifier halts the pipeline. Draft returns to Drafter for re-draft with specific instructions.

## Falsification triggers (Verifier-level)

The Verifier raises a STOP_AND_ASK.md trigger if:
1. A statutory section cited in the draft does not exist or has been repealed
2. Stamp duty computation differs from state schedule by >Rs. 100
3. A clause appears to be reproduced verbatim from a known YC or law firm template
4. The non-compete clause fails ALL THREE limbs of the Section 27 reasonableness test
5. A sweat equity lock-in blocker exists and the Drafter did not flag it
