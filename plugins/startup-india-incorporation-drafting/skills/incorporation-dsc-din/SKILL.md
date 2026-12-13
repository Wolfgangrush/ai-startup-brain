---
name: incorporation-dsc-din
description: Generate a step-by-step process guide for obtaining Digital Signature Certificates (DSC) and Director Identification Numbers (DIN) for Indian company directors. Covers MCA21 portal workflow, certifying authorities, document requirements, and filing timeline. Output is a .md guide, not a legal document. Auto-fires on "draft dsc din guide" or "dsc din process" or "how to get din".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# DSC + DIN Process Guide — Skill

Extends: `skills/_startup_drafting_base/SKILL.md`

## Case-type metadata

```yaml
case_type_line: DSC + DIN PROCESS GUIDE
case_short_code: INC-DSC-DIN
statutory_anchors:
  - Companies Act 2013 (Section 153 — DIN)
  - Companies (Appointment and Qualifications of Directors) Rules 2014
  - Information Technology Act 2000 (Section 3 — DSC)
  - Information Technology (Certifying Authorities) Rules 2000
  - MCA21 portal (public workflow)
jurisdiction: India
output_type: process_guide  # Not a legal document
```

## Case-type specifics

This skill is different from the other drafting skills: its output is a **process guide** (`.md`), not a legal document (`.docx`). It is an operational walkthrough for founders who have never filed on the MCA21 portal.

### DSC process (guide structure)

```
## DIGITAL SIGNATURE CERTIFICATE (DSC)

### What is a DSC?
[Brief explanation: electronic signature recognised under IT Act 2000 §3.
Required for filing on MCA21 portal. Class 2 or Class 3 DSC needed for
company directors.]

### Certifying Authorities
[List of licensed CAs: eMudhra, Sify, NIC, CDAC, Capricorn, etc.
Recommendation: eMudhra or Sify for fastest processing.]

### Step-by-step
1. Visit [CA website]
2. Select "Class 3 DSC — Individual — Director"
3. Fill application form with [Director Name], [PAN], [Email], [Phone]
4. Upload documents:
   - PAN card (self-attested)
   - Aadhaar card (self-attested) or passport / voter ID
   - Passport-size photograph
   - Video verification (some CAs require)
5. Pay fee (Rs. [X] — varies by CA and validity period)
6. Download DSC after verification (typically 1-3 working days)
7. Install DSC in browser / token

### Document checklist per director
- [ ] PAN card (mandatory)
- [ ] Aadhaar / passport / voter ID (any one)
- [ ] Passport-size photograph (JPEG, <100 KB for MCA portal)
- [ ] Email ID and mobile number (active — OTP verification)
```

### DIN process (guide structure)

```
## DIRECTOR IDENTIFICATION NUMBER (DIN)

### What is a DIN?
[Brief explanation: unique 8-digit number assigned to every director
of an Indian company per Companies Act 2013 §153. One DIN per person
for life. Required before filing incorporation.]

### Step-by-step
1. Go to MCA21 portal: https://www.mca.gov.in/
2. Click "Director" → "Apply for DIN"
3. Fill Form DIR-3:
   - Personal details (name, father's name, DOB, gender)
   - Residential address
   - PAN (mandatory for Indian nationals)
   - Phone and email
   - Educational qualification
   - Occupation
4. Upload documents:
   - PAN card
   - Address proof (Aadhaar / passport / voter ID / driving licence)
   - Passport-size photograph
5. Get DIR-3 digitally signed by:
   - A CA / CS / CMA in whole-time practice, OR
   - An existing director of a company (with DIN)
6. Pay filing fee (Rs. 500 for standard processing)
7. Submit on MCA21 portal
8. DIN is issued within 1-2 working days (approved DIR-3)

### Document checklist per director
- [ ] PAN card (mandatory)
- [ ] Address proof (any one: Aadhaar / passport / voter ID / driving licence)
- [ ] Passport-size photograph
- [ ] DIR-3 signed by CA/CS/CMA or existing director
- [ ] Filing fee: Rs. 500

### Timeline
- DSC: 1-3 working days (per director)
- DIN: 1-2 working days from DIR-3 submission
- Total pre-incorporation: 3-7 working days for all directors
```

### Agent behaviour note

The Drafter does NOT auto-fill any MCA21 form. The guide is a markdown document with placeholders replaced from case-facts. The user manually completes the online forms. v0.2 may include MCA21 form auto-fill.

---

## Falsification triggers

1. **MCA21 portal URL or workflow change** → flag + re-validate guide
2. **DIN filing fee change** (MCA notification) → flag + update
3. **DSC class requirement change** (MCA circular) → flag + re-validate
4. **New certifying authority licensed** → update CA list
5. **DIR-3 form revision** → flag + re-validate document checklist
