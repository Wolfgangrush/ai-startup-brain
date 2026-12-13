---
name: employment-posh
description: Draft POSH Policy, Internal Committee constitution memo, and HR Policy Manual for an Indian startup. POSH Act 2013, POSH Rules 2013, Internal Committee (Presiding Officer + employee members + external member), Section 21 Annual Report, DPDP Act 2023 employee data overlay. Auto-fires on "draft posh policy" or "hr policies startup india" or "posh compliance".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# HR Policies + POSH — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md`

## Case-type metadata

```yaml
case_type_line: HUMAN RESOURCES POLICIES (POSH + STANDING ORDERS)
case_short_code: EMPLOYMENT-POSH
document_type: HR Policy Manual with POSH Policy
statutory_anchors:
  - Sexual Harassment of Women at Workplace (Prevention, Prohibition and Redressal) Act 2013
  - POSH Rules 2013
  - Companies Act 2013 (Schedule VII — CSR reporting on gender)
  - DPDP Act 2023 (Sections 4-15 — Data Fiduciary, Consent Manager, Data Principal rights)
  - DPDP Rules 2025 (breach notification, regional language notices)
  - Shops and Establishments Act (state-specific)
  - Industrial Employment (Standing Orders) Act 1946
  - Maternity Benefit Act 1961 (as amended 2017)
  - Indian Stamp Act 1899
```

## Output documents

The `employment-posh` skill generates four documents:

1. **POSH Policy** (.docx) — the mandatory policy document
2. **Internal Committee Constitution Memo** (.docx) — appointment of IC members
3. **POSH Annual Report Stub** (.docx) — Section 21 template
4. **Employee Data Protection Notice** (.docx) — DPDP Act 2023 Data Fiduciary notice

---

## Document 1: POSH Policy

### Structure

1. **Cover Page** — "Policy on Prevention, Prohibition and Redressal of Sexual Harassment at Workplace"
2. **Preamble** — Constitutional mandate (Article 14, 15, 21), Vishaka Guidelines, POSH Act 2013
3. **Definitions** — Sexual harassment, workplace, employee, aggrieved woman, respondent, IC
4. **Scope** — All employees (permanent, temporary, contract, probation), all workplace locations
5. **Internal Committee (IC)** — Constitution, composition, term (3 years), presiding officer
6. **Complaint Procedure** — Written complaint, timeline (within 3 months of incident), format
7. **Conciliation** — Option for conciliation at aggrieved woman's request (no monetary settlement)
8. **Inquiry Procedure** — Notice to respondent (7 days), evidence, examination, cross-examination
9. **Inquiry Report** — Timeline (complete within 90 days), findings, recommendations
10. **Action** — By employer within 60 days of inquiry report: disciplinary action, compensation
11. **Confidentiality** — Section 16: identity of aggrieved woman, respondent, witnesses
12. **Protection Against Victimisation** — No adverse action for filing complaint in good faith
13. **False Complaints** — Malicious complaints: disciplinary action (Section 14)
14. **Awareness and Training** — Orientation for all employees, training for IC members
15. **Display** — Notice board display, company intranet, employee handbook
16. **Annual Report** — Section 21 requirements

### POSH Policy preamble

```
## PREAMBLE

1. The Sexual Harassment of Women at Workplace (Prevention, Prohibition
   and Redressal) Act 2013 ("POSH Act") mandates that every workplace
   with 10 or more employees shall constitute an Internal Committee to
   receive and redress complaints of sexual harassment.

2. This Policy is framed in compliance with the POSH Act and the POSH
   Rules 2013, and is informed by the Vishaka Guidelines laid down by
   the Supreme Court of India in Vishaka & Ors. v. State of Rajasthan
   (1997) 6 SCC 241.

3. The Company is committed to providing a safe, dignified, and
   harassment-free workplace for all employees, regardless of gender,
   and has zero tolerance for sexual harassment in any form.

4. This Policy applies to all employees (permanent, temporary, ad-hoc,
   contractual, probationers, trainees), and covers conduct at the
   workplace, during work-related travel, and at work-related events
   (including virtual meetings and online communication).
```

---

## Document 2: Internal Committee Constitution Memo

```
## INTERNAL COMMITTEE CONSTITUTION

Pursuant to Section 4 of the POSH Act 2013, the Company constitutes an
Internal Committee ("IC") with the following composition:

### Composition

1. Presiding Officer:
   Name: [Name]
   Designation: [Senior-level woman employee]
   Contact: [Email, phone]

2. Employee Members (at least 2):
   (a) Name: [Name], Designation: [Designation]
   (b) Name: [Name], Designation: [Designation]
   [At least one member should have a background in law or social work]

3. External Member:
   Name: [Name]
   Organisation: [NGO / Law firm]
   Expertise: [Experience in addressing sexual harassment / women's rights]
   [Appointed for a term of 3 years, per Section 4(2)(c)]

### Terms

- The IC shall serve for a term of 3 years from the date of constitution.
- Members may be re-appointed for additional terms.
- In the event of a vacancy (resignation, termination, or expiry of term),
  the vacancy shall be filled within 60 days.
- At least 50% of IC members shall be women.
```

[DRAFTER NOTE: The external member is mandatory and must be a person
"familiar with the issues relating to sexual harassment." The Company
must issue an appointment letter to the external member.]

---

## Document 3: POSH Annual Report Stub (Section 21)

```
## ANNUAL REPORT UNDER SECTION 21

The Presiding Officer of the Internal Committee shall prepare an Annual
Report for the financial year [YYYY-YYYY], containing:

1. Number of complaints of sexual harassment received during the year: [N]
2. Number of complaints disposed of during the year: [N]
3. Number of complaints pending at the end of the year: [N]
   (with reasons for pendency and timeline for disposal)
4. Number of cases where conciliation was attempted: [N]
5. Number of cases where conciliation was successful: [N]
6. Number of cases where inquiry was conducted: [N]
7. Number of cases where disciplinary action was taken: [N]
8. Number of training / awareness programmes conducted: [N]
9. Number of employees covered by training programmes: [N]
10. Number of IC meetings held during the year: [N]

The Annual Report shall be:
- Submitted to the Board of Directors / Senior Management
- Included in the Directors' Report (for companies required to prepare
  a Directors' Report under the Companies Act 2013)
- Filed with the District Officer (where applicable)

Dated: [DD.MM.YYYY]
Presiding Officer: [Signature]
```

---

## Document 4: Employee Data Protection Notice (DPDP Act 2023)

```
## EMPLOYEE DATA PROTECTION NOTICE
(under the Digital Personal Data Protection Act 2023)

### 1. Data Fiduciary
[Company Name] ("Company") is the Data Fiduciary for the personal data
it collects and processes about its employees.

### 2. Purpose of Processing
The Company processes employee personal data for the following purposes:
(a) Payroll processing and statutory compliance (EPF, ESI, PT, TDS)
(b) Performance management and appraisals
(c) Leave and attendance management
(d) Background verification
(e) Regulatory compliance and audit
(f) Internal communication and IT system administration

### 3. Categories of Personal Data Collected
(a) Identity data: Name, photograph, PAN, Aadhaar (if provided), date of birth
(b) Contact data: Address, email, phone number, emergency contact
(c) Employment data: Employment history, qualifications, performance records
(d) Financial data: Bank account details, salary details, tax declarations
(e) Health data: Medical records, insurance claims (processed with explicit consent)

### 4. Legal Basis
Processing is carried out on the basis of:
(a) Employment contract (necessity for performance)
(b) Statutory compliance (legal obligation)
(c) Consent (for purposes beyond the employment contract, e.g. health data)

### 5. Retention Period
| Data category | Retention period |
|---|---|
| Employment records (contract, salary) | Duration of employment + 7 years |
| Statutory records (EPF, ESI, PT, TDS) | As required by applicable statute |
| Performance records | Duration of employment + 3 years |
| Health and insurance records | Duration of employment + 7 years |
| Background verification | Duration of employment + 1 year |

### 6. Employee Rights
As a Data Principal under the DPDP Act 2023, the employee has the right to:
(a) Access personal data held by the Company
(b) Request correction or erasure of personal data
(c) Withdraw consent (where processing is based on consent)
(d) File a grievance with the Company's Grievance Officer
(e) File a complaint with the Data Protection Board of India

### 7. Grievance Officer
Name: [Name]
Designation: [Designation]
Email: [Email]
Phone: [Phone]
```

---

## Falsification triggers

1. **POSH Act amendment** → re-validate IC composition, complaint procedure, timelines
2. **POSH Rules amendment** → re-validate IC term, reporting format
3. **DPDP Act 2023 amendment** → re-validate Data Fiduciary obligations, retention periods
4. **DPDP Rules 2025 notification** → re-validate breach notification period, consent language
5. **Maternity Benefit Act amendment** → re-validate leave and benefit provisions
6. **Shops & Establishments Act amendment** in any of 4 states → re-validate leave, working hours
7. **Vishaka Guidelines judicial interpretation shift** → re-validate policy preamble language
