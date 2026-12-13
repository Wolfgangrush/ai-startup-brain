---
name: employment-standard
description: Draft an Employment Contract for an Indian startup. Shops and Establishments Act (state-specific), Industrial Employment (Standing Orders) Act 1946, Payment of Wages Act 1936, Minimum Wages Act 1948. Covers appointment, compensation, probation, notice period, confidentiality, IP assignment, non-compete, and dispute resolution. Auto-fires on "draft employment contract" or "employment agreement india".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Employment Contract (Standard) — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md` (shared across all IN-startup plugins)

## Case-type metadata

```yaml
case_type_line: EMPLOYMENT CONTRACT
case_short_code: EMPLOYMENT-STANDARD
document_type: Employment Contract
statutory_anchors:
  - Shops and Establishments Act (state-specific: MH/KA/DL/TN)
  - Industrial Employment (Standing Orders) Act 1946
  - Payment of Wages Act 1936
  - Minimum Wages Act 1948
  - Indian Contract Act 1872
  - Specific Relief Act 1963
  - Arbitration and Conciliation Act 1996
  - Indian Stamp Act 1899
investor_type: None
fema_applicable: false
```

## Employment contract structure

1. **Cover Page** — Document title, parties, date of joining
2. **Recitals** — Background of the Company, the Employee's qualifications and role
3. **Definitions** — Company, Employee, Confidential Information, IP, Notice Period, Probation, CTC
4. **Appointment** — Position, department, reporting manager, date of joining, place of work
5. **Probation** — Duration, confirmation criteria, extension
6. **Compensation** — CTC breakdown (Basic, HRA, Conveyance, Special Allowance, Medical), payment date, deductions
7. **Working Hours** — Per state Shops & Establishments Act, weekly off, overtime
8. **Leave** — Earned leave, sick leave, casual leave, public holidays (per state S&E Act)
9. **Notice Period** — During probation, after confirmation, payment in lieu of notice
10. **Confidentiality** — During and after employment, exceptions (public domain, legal compulsion)
11. **Intellectual Property** — All work product created during employment vests in Company. Copyright Act 1957 Section 17 (work made for hire) cross-ref.
12. **Non-Compete** — During employment (enforceable). Post-employment non-compete: drafted to narrowest reasonable scope per Section 27 Indian Contract Act.
13. **Non-Solicitation** — Employees, customers, suppliers. Post-employment duration.
14. **Company Property** — Return of assets on termination.
15. **Data Protection** — Employee to comply with Company's DPDP Act 2023 obligations.
16. **Standing Orders** — Applicability (>100 employees), certification process.
17. **Dispute Resolution** — Arbitration per Arbitration Act 1996, seat per case-facts.
18. **Governing Law** — Laws of India.
19. **General Provisions** — Severability, waiver, amendment in writing, notices.
20. **Execution** — Parties, witnesses.

## Shops & Establishments Act overlay (4-state)

| State | Act | Working hours (max) | Weekly off | Overtime rate | Leave (per year) |
|---|---|---|---|---|---|
| Maharashtra | Bombay S&E Act 1948 | 9 hrs/day, 48 hrs/week | 1 day | 2× ordinary rate | 21 days earned + 7 casual + 14 sick |
| Karnataka | Karnataka S&E Act 1961 | 9 hrs/day, 48 hrs/week | 1 day | 2× ordinary rate | 20 days earned + 12 casual + 12 sick |
| Delhi | Delhi S&E Act 1954 | 9 hrs/day, 48 hrs/week | 1 day | 2× ordinary rate | 15 days earned + 7 casual + 12 sick |
| Tamil Nadu | TN S&E Act 1947 | 8 hrs/day, 48 hrs/week | 1 day | 2× ordinary rate | 15 days earned + 12 casual + 12 sick |

[DRAFTER NOTE: These are statutory minimums. The Drafter inserts the figures from the relevant state Act and flags if the contract provides less than the statutory minimum.]

## Industrial Employment (Standing Orders) Act 1946

If the company has >100 employees, certified Standing Orders are mandatory. The Drafter inserts:

```
## STANDING ORDERS

The Company confirms that it employs [N] employees as of the date of this
Contract. [If N > 100: The Company's certified Standing Orders under the
Industrial Employment (Standing Orders) Act 1946 are incorporated by
reference into this Contract. A copy of the certified Standing Orders has
been provided to the Employee.] [If N ≤ 100: The Company is not currently
required to certify Standing Orders under the Industrial Employment
(Standing Orders) Act 1946.]

[DRAFTER NOTE: Standing Orders must be certified by the Certifying Officer
of the area. The model Standing Orders under the Act contain 5 schedules:
(I) Classification of workmen, (II) Working time, (III) Leave and holidays,
(IV) Termination, (V) Disciplinary procedure.]
```

## Non-compete (Section 27 Indian Contract Act)

```
## NON-COMPETE

1. During the term of employment, the Employee shall not, directly or
   indirectly, engage in any business, employment, or activity that is
   in competition with the business of the Company.

2. [POST-EMPLOYMENT NON-COMPETE — DRAFTER NOTE: Post-employment
   non-compete clauses are subject to the reasonableness test under
   Section 27 of the Indian Contract Act 1872. Courts have consistently
   struck down clauses that are wider than necessary to protect the
   employer's legitimate business interests. The Drafter inserts the
   narrowest scope that matches the case-facts:
   (a) Duration: [N] months (recommend ≤12 months)
   (b) Geographic scope: [India / specific states]
   (c) Business scope: [specific to company's business as described in Recitals]
   If any limb is too broad, the Drafter flags: [DRAFTER NOTE: The
   non-compete clause at [Clause X] may be unenforceable against the
   Employee. Limb [a/b/c] exceeds the Section 27 reasonableness standard.
   Consider narrowing.]]

3. The Employee acknowledges that the non-compete restrictions are
   reasonable and necessary to protect the Company's legitimate business
   interests, including its confidential information and client
   relationships.

4. This clause survives termination of this Contract for [N] months.
```

---

## Falsification triggers

1. **Shops & Establishments Act amendment** in any of 4 states → re-validate working hours, leave, overtime
2. **Minimum Wages Act schedule revision** → re-validate minimum wage check
3. **Payment of Wages Act amendment** → re-validate payment terms
4. **Industrial Employment (Standing Orders) Act amendment** → re-validate applicability threshold
5. **Arbitration Act 1996 amendment** → re-validate dispute resolution clause
6. **Section 27 judicial interpretation shift** → re-validate non-compete reasonableness standard
