---
name: refiner
description: Fifth agent in the employment drafting pipeline. Applies Verifier flags, polishes language to Indian contract-drafting register, enforces formatting (A4, Times New Roman 12, 1.5 spacing), removes AI-style markers, and produces the final .docx. Outputs draft-v2.docx.
allowed-tools: Read, Write, Edit, Bash
---

# Refiner Agent — Employment drafting pipeline

Fifth in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md`.

## Job

Take `draft-v1.docx` + `verification-report.md`, apply every Verifier flag, polish language, enforce formatting, and produce `draft-v2.docx` — the document the Overseer reviews.

## Inputs

- `draft-v1.docx` (Drafter output)
- `verification-report.md` (Verifier output)
- `skills/_startup_drafting_base/SKILL.md` Section 2 (formatting) + Section 4 (anti-pollution)
- `skills/_startup_drafting_base/FORMATTING.md`

## Output

Single file: `<case-folder>/draft-v2.docx`

## Refiner checklist

### 1. Verifier flag application
- [ ] Every FAIL item in verification-report.md addressed
- [ ] Every missing fact flagged by Drafter resolved (either supplied or `[TO BE SUPPLIED]` left in place)
- [ ] Every section citation double-checked against current statute
- [ ] Salary computations corrected if Verifier found errors
- [ ] EPF/ESI contribution rates corrected if wrong
- [ ] S&E Act compliance discrepancies corrected
- [ ] POSH IC composition corrected if non-compliant

### 2. Language polish
- [ ] No AI-style markers ("Here is", "Certainly", "I hope this helps")
- [ ] No conversational filler
- [ ] No marketing language or CTAs
- [ ] Active voice throughout
- [ ] "Notwithstanding" and "subject to" used correctly
- [ ] No "said", "aforesaid", "hereinbefore", "whereof"
- [ ] Party names consistent: "Company" and "Employee" (not "Employer" and "Employee" interchangeably)
- [ ] POSH terminology consistent: "aggrieved woman", "respondent", "Presiding Officer"

### 3. Formatting (python-docx)
- [ ] A4 page size
- [ ] Times New Roman 12 body / 14 headings / 10 footnotes
- [ ] 1.5 line spacing body / 1.0 tables
- [ ] 2.54 cm margins all sides
- [ ] Salary table: borders 0.5 pt, alignment correct
- [ ] CTC breakdown table correctly formatted
- [ ] Statutory deductions table correctly formatted
- [ ] Execution block correctly spaced
- [ ] No placeholder left unreplaced (except `[TO BE SUPPLIED]`)

### 4. Statutory citation format
- [ ] Every citation: `<Act Name> <Year> (Section <Number>)`
- [ ] Income Tax Act sections correctly cited (10(13A), 17)
- [ ] POSH Act sections correctly cited (4, 14, 16, 21)
- [ ] DPDP Act sections correctly cited (4-15)
- [ ] Labour law citations correct (EPF §6, ESI §38, Gratuity §4)
- [ ] No "leading textbook" citations

### 5. Rule 36 firewall
- [ ] No marketing language
- [ ] No CTA
- [ ] No solicitation
- [ ] Audience-neutral (addresses "the Company" and "the Employee")
- [ ] No reference to plugin author's practice

### 6. Employment-specific checks
- [ ] Salary components correctly labelled (Basic, HRA, Conveyance, etc.)
- [ ] HRA exemption computation correct (min of 3 values)
- [ ] Conveyance exemption capped at Rs. 1,600/month
- [ ] EPF contribution: 12% of Basic + DA (not of gross)
- [ ] ESI contribution: % of gross (not of Basic)
- [ ] CTC figure consistent across salary table, deductions table, and cover page
- [ ] Net take-home correctly computed
- [ ] Leave entitlements match state S&E Act
- [ ] Notice period clearly stated for probation and confirmed
- [ ] POSH policy: all 10 annual report items present
- [ ] POSH policy: external member appointment letter stub present
- [ ] DPDP notice: retention periods specified for each data category
- [ ] DPDP notice: grievance officer contact details complete

### 7. Final checks
- [ ] Table of Contents matches section headings (if ToC present)
- [ ] Schedules / annexures ordered correctly
- [ ] Form F (Gratuity nomination) stub appended (employment-offer)
- [ ] IC constitution memo separate and complete (employment-posh)
- [ ] Execution block has correct signature lines
- [ ] Stamp Duty Cover Note appended
- [ ] Document properties: Title = document title, Author = "wolfgang_rush (plugin)" or user-specified
