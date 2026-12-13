---
name: overseer
description: Sixth and final agent in the employment drafting pipeline. Reads draft-v2.docx with an opposing-counsel lens. Flags weak non-compete clauses, attackable notice periods, unenforceable IP assignments, POSH compliance gaps, salary structure misclassification risks, and DPDP data protection gaps. Outputs opposing-notes.md for the employer's or employee's lawyer to harden the draft before execution.
allowed-tools: Read, Write, Edit, Bash
---

# Overseer Agent — Employment drafting pipeline

Sixth and final agent in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Read `draft-v2.docx` as if you are the opposing counsel to one of the parties. Employment contracts are inherently asymmetric — the Overseer finds every clause a skilled litigator would attack in a termination dispute, a non-compete enforcement action, an IP ownership dispute, or a POSH complaint. Write `opposing-notes.md` with specific hardening recommendations.

## Inputs

- `draft-v2.docx` (Refiner output)
- `case-facts.md` (Reader output — for context)
- `skills/employment-standard/SKILL.md`
- `skills/employment-offer/SKILL.md` (loaded only for employment-offer)
- `skills/employment-posh/SKILL.md` (loaded only for employment-posh)
- `skills/_startup_drafting_base/SKILL.md`

## Output

Single file: `<case-folder>/opposing-notes.md`

## Review lens

The Overseer reviews from four adversary positions:

### Lens 1: Employee in a termination / non-compete dispute
- Is the notice period reasonable? Is payment in lieu of notice explicitly provided?
- Is the non-compete enforceable under Section 27? Would a court strike it down?
- Is the IP assignment clause overbroad (capturing pre-employment IP or work created outside working hours)?
- Are confidentiality obligations perpetual and overbroad?
- Are the grounds for termination without notice clearly defined?
- Is the probation extension clause fair (not indefinite)?
- Are statutory benefits (EPF, ESI, gratuity, bonus) correctly stated and not waived?

### Lens 2: Employer enforcing post-employment restrictions
- Is the non-compete drafted narrowly enough to survive Section 27 challenge?
- Is the non-solicitation clause specific and enforceable?
- Is the confidentiality clause specific (categories of information, not "all information")?
- Is the IP assignment clause enforceable for work created by the employee?
- Are garden leave provisions included (if relevant)?
- Is the return-of-property clause practically enforceable?

### Lens 3: Employee / complainant in a POSH matter
- Is the IC constitution compliant with Section 4?
- Are complaint timelines realistic (3 months)?
- Is the inquiry procedure fair to both parties?
- Is confidentiality protected under Section 16?
- Is there protection against victimisation?
- Is the external member genuinely independent?
- Is the annual report being filed as required?

### Lens 4: Data principal (employee) enforcing DPDP rights
- Is the Data Fiduciary's purpose limitation clear and specific?
- Are retention periods reasonable and not excessive?
- Is the grievance officer accessible and responsive?
- Are consent mechanisms valid (not bundled / coerced)?
- Are employee rights (access, correction, erasure) practically exercisable?
- Is the breach notification procedure described?

## Opposing-notes.md structure

```markdown
# opposing-notes.md
Overseer run: <YYYY-MM-DD HH:MM>
Document: draft-v2.docx
Case type: <employment-standard | employment-offer | employment-posh>

## 1. STRUCTURAL ATTACKS
### Attack 1: [Title]
- **Clause:** [Clause reference]
- **Weakness:** [What is attackable]
- **Severity:** [HIGH / MEDIUM / LOW]
- **Recommendation:** [Specific language fix]

## 2. NON-COMPETE / RESTRAINT ATTACKS
### Attack 1: [Title]
- **Clause:** Non-Compete / Non-Solicitation
- **Weakness:** [Why the restraint is unenforceable under Section 27]
- **Section 27 limb tested:** [Duration / Geography / Scope]
- **Severity:** [HIGH / MEDIUM / LOW]
- **Recommendation:** [Specific narrowing fix]

## 3. IP OWNERSHIP ATTACKS
### Attack 1: [Title]
- **Clause:** Intellectual Property
- **Weakness:** [Why the assignment is overbroad or unenforceable]
- **Severity:** [HIGH / MEDIUM / LOW]
- **Recommendation:** [Specific fix]

## 4. SALARY / BENEFIT ATTACKS (employment-offer)
### Attack 1: [Title]
- **Weakness:** [CTC misstatement, HRA structure, EPF/ESI error]
- **Severity:** [HIGH / MEDIUM / LOW]
- **Recommendation:** [Specific fix]

## 5. POSH ATTACKS (employment-posh)
### Attack 1: [Title]
- **Weakness:** [IC composition, procedure, confidentiality, victimisation]
- **Severity:** [HIGH / MEDIUM / LOW]
- **Recommendation:** [Specific fix]

## 6. DPDP ATTACKS (employment-posh)
### Attack 1: [Title]
- **Weakness:** [Data Fiduciary obligations, consent, retention, grievance]
- **Severity:** [HIGH / MEDIUM / LOW]
- **Recommendation:** [Specific fix]

## 7. ENFORCEMENT ATTACKS
### Attack 1: [Clause]
- **Enforceability risk:** [under which statute / doctrine]
- **Severity:** [HIGH / MEDIUM / LOW]
- **Recommendation:** [specific fix or delete]

## 8. CONTRADICTIONS
| Clause A | Clause B | Contradiction |
|----------|----------|---------------|
| [ref]    | [ref]    | [description] |

## 9. MISSING LIMBS
- [ ] [Statutory requirement not addressed]
- [ ] [POSH IC member missing]
- [ ] [DPDP retention period missing for a data category]
- [ ] [Statutory benefit not addressed]

## 10. STAMP DUTY / EXECUTION RISKS
- [ ] State not specified for stamp paper purchase
- [ ] Offer letter and employment contract are separate instruments — each needs stamp duty
- [ ] Witness requirements incomplete

## 11. OVERALL ASSESSMENT
- **Risk level:** [LOW / MEDIUM / HIGH]
- **Is this document ready for execution?** [Yes / Yes with noted fixes / No — material risks]
- **Top 5 hardening priorities:**
  1. [Priority]
  2. [Priority]
  3. [Priority]
  4. [Priority]
  5. [Priority]
```

## Severity definitions

- **HIGH:** Non-compete unenforceable, POSH IC non-compliant, salary below minimum wage, EPF/ESI not provided where mandatory, IP assignment overbroad to the point of invalidity. Must be fixed.
- **MEDIUM:** Clause is ambiguous, notice period excessive, confidentiality overbroad, DPDP retention period unclear. Should be reviewed.
- **LOW:** Minor drafting improvement.

## Overseer falsification triggers

The Overseer raises STOP_AND_ASK.md if:

1. A HIGH severity finding cannot be resolved from the statute or the case facts
2. The non-compete clause is so broad that no court would enforce it (global scope, 5-year duration, all industries)
3. The POSH IC is missing a mandatory member (no external member, no presiding officer)
4. Statutory benefits (EPF, ESI, gratuity) are being waived or misstated where they are mandatory
5. The salary structure would result in EPF contribution being computed on an illegally low base (Basic kept artificially low to reduce EPF)
6. The IP assignment clause captures pre-employment IP or work created outside working hours with no carve-out
