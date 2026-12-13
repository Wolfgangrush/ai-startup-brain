---
name: employment-offer
description: Draft an Offer Letter with compliant salary structure for an Indian startup. Income Tax Act 1961 (Basic/HRA/Allowance), EPF & MP Act 1952, ESI Act 1948, Payment of Gratuity Act 1972, Payment of Bonus Act 1965. CTC breakdown with statutory deductions, EPF/ESI eligibility check, and Gratuity nomination stub. Auto-fires on "draft offer letter" or "appointment letter india".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Offer Letter + Salary Structure — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md`

## Case-type metadata

```yaml
case_type_line: OFFER LETTER / APPOINTMENT LETTER
case_short_code: EMPLOYMENT-OFFER
document_type: Offer Letter with Salary Structure
statutory_anchors:
  - Income Tax Act 1961 (Section 17 — Salary, Perquisites)
  - EPF & MP Act 1952 (Section 6 — Contributions)
  - ESI Act 1948 (Section 38 — Contributions)
  - Payment of Gratuity Act 1972 (Section 4 — Nomination)
  - Payment of Bonus Act 1965 (Section 10 — Minimum Bonus)
  - Minimum Wages Act 1948
  - Indian Contract Act 1872
  - Indian Stamp Act 1899
```

## Offer letter structure

1. **Cover Page** — Letterhead, date, reference number
2. **Opening** — Appointment confirmation, position, department, date of joining
3. **Compensation** — CTC breakdown table, monthly gross, statutory deductions
4. **Probation and Confirmation** — Duration, criteria
5. **Place of Work** — Location, transfer clause
6. **Working Hours** — Per state S&E Act
7. **Leave** — Entitlements per state S&E Act
8. **Notice Period** — During and after probation
9. **Statutory Benefits** — EPF, ESI, Gratuity, Bonus
10. **Company Policies** — Subject to HR policies, code of conduct, IT policy
11. **Confidentiality** — Standard undertaking
12. **Background Verification** — Subject to satisfactory verification
13. **Acceptance** — Sign and return copy within [N] days
14. **Execution** — Authorised signatory

## Indian salary structure

The Drafter builds a CTC breakdown table:

```
## COMPENSATION STRUCTURE (PER MONTH)

| Component | Amount (Rs.) | Taxable? | Remarks |
|---|---|---|---|
| Basic Salary | [Amount] | Fully taxable | Typically 40-50% of CTC |
| House Rent Allowance (HRA) | [Amount] | Exempt per Section 10(13A)* | Metro: 50% of Basic; Non-metro: 40% |
| Conveyance Allowance | [Amount] | Exempt up to Rs. 1,600/month | Above Rs. 1,600 is taxable |
| Medical Allowance | [Amount] | Exempt up to Rs. 15,000/year** | Requires bills |
| Special Allowance | [Amount] | Fully taxable | Balancing figure |
| **Total Monthly Gross** | **[Sum]** | | |
| **Total Annual CTC** | **[Sum × 12 + variable]** | | |

*HRA exemption = min(Actual HRA, 50% of Basic (metro), 40% (non-metro), Rent paid - 10% of Basic)
**Medical allowance exemption requires submission of bills.

## STATUTORY DEDUCTIONS (PER MONTH)

| Deduction | Employee Contribution | Employer Contribution | Authority |
|---|---|---|---|
| EPF | 12% of Basic + DA = Rs. [A] | 12% of Basic + DA (8.33% pension) = Rs. [B] | EPFO |
| ESI | 0.75% of Gross = Rs. [C] | 3.25% of Gross = Rs. [D] | ESIC |
| Professional Tax | Rs. [E] per month | — | State |
| TDS | Rs. [F] per month (estimated) | — | IT Dept |

## NET TAKE-HOME

Gross Monthly: Rs. [Gross]
Less: EPF (employee): Rs. [A]
Less: ESI (employee): Rs. [C]
Less: Professional Tax: Rs. [E]
Less: TDS: Rs. [F]
Net Take-Home: Rs. [Net]
```

## EPF & MP Act 1952

```
## EMPLOYEES' PROVIDENT FUND (EPF)

1. The Company is [covered under / not covered under] the EPF & MP Act 1952.

2. [If covered: The Employee will be enrolled under the EPF Scheme. Employee
   contribution at 12% of Basic + Dearness Allowance shall be deducted from
   the monthly salary. The Company will make a matching contribution of 12%
   (8.33% to Employees' Pension Scheme, 3.67% to EPF).]

3. [If not covered (≤20 employees): The Company does not currently meet the
   statutory threshold for mandatory EPF coverage. The Company may voluntarily
   opt for EPF coverage.]

4. UAN: [To be generated / Existing UAN for transfer]
```

## ESI Act 1948

```
## EMPLOYEES' STATE INSURANCE (ESI)

1. The Company is [covered under / not covered under] the ESI Act 1948.

2. [If covered (>10 employees, wage ≤Rs. 21,000): The Employee will be
   registered under the ESI Scheme. Employee contribution at 0.75% of gross
   wages shall be deducted. The Company will contribute 3.25% of gross wages.]

3. [If employee's wage > Rs. 21,000: The Employee's wage exceeds the ESI
   wage threshold. ESI is not applicable.]
```

## Gratuity (Payment of Gratuity Act 1972)

```
## GRATUITY

1. The Employee shall be entitled to gratuity under the Payment of Gratuity
   Act 1972 on completion of 5 years of continuous service (or earlier in
   case of death or disablement).

2. Gratuity = (Last drawn Basic + DA) × 15/26 × Number of years of service.

3. The Employee shall submit Form F (Nomination) within 30 days of joining.

[DRAFTER NOTE: The Drafter appends a Form F (Gratuity Nomination) stub
as an annexure to the offer letter.]
```

## Bonus (Payment of Bonus Act 1965)

```
## BONUS

1. [If ≤20 employees: The Company is not currently covered under the Payment
   of Bonus Act 1965.]

2. [If >20 employees: The Company is covered under the Payment of Bonus Act
   1965. The Employee is entitled to a minimum bonus of 8.33% of Basic + DA
   (up to a maximum of 20%), payable within 8 months of the close of the
   financial year.]
```

---

## Falsification triggers

1. **Income Tax Act amendment** → re-validate salary component tax treatment (HRA, conveyance, medical)
2. **EPF wage threshold change** (annual revision) → re-validate applicability
3. **ESI wage threshold change** (annual revision) → re-validate applicability
4. **Gratuity Act amendment** → re-validate eligibility calculation
5. **Bonus Act amendment** → re-validate minimum bonus rate and eligibility
6. **Minimum Wages Act schedule revision** → re-validate minimum wage
7. **Professional tax slab change** (state-specific) → re-validate deduction
