---
name: refiner
description: Fifth agent in the iSAFE drafting pipeline. Applies Verifier flags, polishes language to Indian contract-drafting register, enforces formatting (A4, Times New Roman 12, 1.5 spacing), removes AI-style markers, and produces the final .docx. Outputs draft-v2.docx.
allowed-tools: Read, Write, Edit, Bash
---

# Refiner Agent — iSAFE drafting pipeline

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
- [ ] CCPS conversion formula corrected if Verifier found mathematical error
- [ ] FMV computation corrected if Verifier found inconsistency
- [ ] Stamp duty computation corrected if Verifier found discrepancy
- [ ] Sectoral cap check corrected if Verifier found error

### 2. Language polish
- [ ] No AI-style markers ("Here is", "Certainly", "I hope this helps", "Let me draft")
- [ ] No conversational filler
- [ ] No marketing language or CTAs
- [ ] Active voice throughout
- [ ] "Notwithstanding" and "subject to" used correctly
- [ ] No "said", "aforesaid", "hereinbefore", "whereof" (unless in a statutory quotation)
- [ ] Party names consistent throughout (no "Investor" in one clause and "Subscriber" in another)
- [ ] Defined terms capitalised and used consistently
- [ ] "CCPS" used consistently (not "CCPS" / "Preference Shares" / "Shares" interchangeably)
- [ ] Financial instrument terminology correct: "Conversion Price" not "Strike Price"; "Valuation Cap" not "Cap"; "Discount Rate" not "Discount"

### 3. Formatting (python-docx)
- [ ] A4 page size
- [ ] Times New Roman 12 body / 14 headings / 10 footnotes
- [ ] 1.5 line spacing body / 1.0 tables
- [ ] 2.54 cm margins all sides
- [ ] Page numbers bottom-centre (cover page unnumbered)
- [ ] Table borders 0.5 pt
- [ ] Execution block correctly spaced
- [ ] No placeholder left unreplaced (except `[TO BE SUPPLIED]` markers)
- [ ] CCPS conversion formula table correctly formatted
- [ ] FMV computation table correctly formatted

### 4. Statutory citation format
- [ ] Every citation follows the format: `<Act Name> <Year> (Section <Number>)`
- [ ] Only current short titles used
- [ ] No "leading textbook" citations
- [ ] Verbatim statutory text is quoted + end-noted
- [ ] FEMA references correct: "FEM (Non-Debt Instruments) Rules 2019" not "FEMA Regulations"
- [ ] RBI Master Direction correctly cited

### 5. Rule 36 firewall
- [ ] No marketing language
- [ ] No CTA
- [ ] No solicitation
- [ ] Audience-neutral (addresses "the Company" and "the Investor")
- [ ] No reference to plugin author's practice

### 6. iSAFE-specific checks
- [ ] Conversion formula uses "lower of" not "lesser of" (Indian drafting convention)
- [ ] Trigger Events unambiguously defined
- [ ] QFR threshold clearly stated as a Rs. amount
- [ ] Long-Stop Date mechanism correct: investor election, not automatic
- [ ] Section 42 compliance block complete and accurate
- [ ] For foreign route: FEMA compliance block complete
- [ ] For foreign route: FC-GPR instructions accurate and complete
- [ ] MFN clause election period clearly stated
- [ ] Pro Rata formula clearly stated
- [ ] Information rights specify reporting deadlines (45 days / 180 days)

### 7. Final checks
- [ ] Table of Contents matches actual section headings (if ToC present)
- [ ] Schedules ordered correctly
- [ ] Annexure markers match schedule references
- [ ] Execution block has correct number of signature lines (Company + Investor)
- [ ] Stamp Duty Cover Note appended
- [ ] Document properties: Title = document title, Author = "wolfgang_rush (plugin)" or user-specified
