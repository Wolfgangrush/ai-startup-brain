---
name: incorporation-s10a
description: Draft a Section 10A commencement of business declaration (Form INC-20A) for an Indian private limited company. Computes the 180-day window from incorporation date, flags if the window is approaching or has passed, and includes late filing advisory with additional fee computation. Produces .docx declaration stub. Auto-fires on "draft section 10a declaration" or "form inc 20a" or "commencement of business".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Section 10A Commencement Declaration — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md`

## Case-type metadata

```yaml
case_type_line: DECLARATION UNDER SECTION 10A OF THE COMPANIES ACT 2013
case_short_code: INC-S10A
statutory_anchors:
  - Companies Act 2013 (Section 10A)
  - Companies (Incorporation) Rules 2014
  - Form INC-20A (MCA21)
jurisdiction: India
output_type: declaration_stub
```

## Statutory provision (Section 10A, verbatim)

Section 10A of the Companies Act 2013 (inserted by the Companies (Amendment) Act 2019, effective from [date]):

> "A company having a share capital shall not commence its business or exercise any borrowing powers unless —
> (a) a declaration is filed by a director with the Registrar in Form INC-20A within a period of one hundred and eighty days of the date of incorporation of the company ... that every subscriber to the memorandum has paid the value of the shares agreed to be taken by him ... and
> (b) the company has filed with the Registrar a verification of its registered office ..."

Penalty: Section 10A(2) — company liable to a penalty of Rs. 50,000 and every officer in default liable to Rs. 1,000 per day (up to Rs. 1,00,000).

## 180-day window computation

The Format agent computes:

```
Incorporation date: [DD.MM.YYYY] (from CIN / Certificate of Incorporation)
180th day: incorporation_date + 180 days
Today: [DD.MM.YYYY]
Days elapsed since incorporation: [N]
Days remaining in 180-day window: [180 - N]

Status:
  Days remaining > 30: WITHIN WINDOW — file comfortably
  Days remaining 1-30:  APPROACHING DEADLINE — file immediately
  Days remaining ≤ 0:  WINDOW EXPIRED — late filing, penalty applies
```

## Declaration structure

```
FORM INC-20A
DECLARATION UNDER SECTION 10A OF THE COMPANIES ACT 2013

[Pursuant to Section 10A of the Companies Act 2013 and Rule [X] of
the Companies (Incorporation) Rules 2014]

To,
The Registrar of Companies,
[State],
[City].

Sir/Madam,

I, [Director Name], Director of [Company Name] (CIN: [CIN]), having
been authorised by the Board of Directors vide resolution dated
[DD.MM.YYYY], do hereby declare and certify as follows:

1. That the Company was incorporated on [DD.MM.YYYY] under the
   Companies Act 2013 as a private limited company.

2. That every subscriber to the Memorandum of Association of the
   Company has paid the value of the shares agreed to be taken by
   them as per the subscription clause of the Memorandum.

3. That the total amount paid by the subscribers is Rs. [Amount]
   against [Number] equity shares of Rs. [Face Value] each.

4. That the registered office of the Company has been verified by
   the Registrar of Companies and the Company has filed Form
   INC-22 with the Registrar.

5. That the Company has not commenced its business or exercised
   any borrowing powers as on the date of this declaration.

6. That the Company has opened a bank account in the name of the
   Company with [Bank Name, Branch] and the paid-up share capital
   has been deposited in the said account.

I declare that the above particulars are true and correct to the
best of my knowledge and belief, and nothing material has been
concealed.

Place: [Place]
Date: [DD.MM.YYYY]

[Signature placeholder]
[Director Name]
DIN: [DIN]
Director
```

## Late filing advisory

If the 180-day window has expired, the Drafter appends:

```
## LATE FILING ADVISORY

The 180-day window under Section 10A expired on [DD.MM.YYYY]
([N] days ago).

The Company must:
1. File Form INC-20A immediately with the additional fee applicable
   for late filing (fee computed under the Companies (Registration
   Offices and Fees) Rules 2014).
2. The penalty under Section 10A(2) may also apply:
   - Company: Rs. 50,000
   - Every officer in default: Rs. 1,000 per day of default
     (maximum Rs. 1,00,000 per officer).

THIS IS A CRITICAL COMPLIANCE DEADLINE. The Company cannot commence
business or exercise borrowing powers until INC-20A is filed.

[DRAFTER NOTE: This plugin provides the declaration stub. The
company must engage a practising CA/CS/CMA to certify and file the
Form INC-20A on the MCA21 portal. The penalty amounts stated above
are as per the Companies Act 2013 as of the currency date of this
plugin. Verify the current penalty on the MCA portal.]
```

---

## Falsification triggers

1. **Section 10A amendment** (including 180-day period change) → re-validate window computation
2. **Form INC-20A revision by MCA** → re-validate declaration structure
3. **Penalty amount change** (Companies Act amendment) → re-validate advisory
4. **Additional requirements added by MCA circular** → flag + update checklist
5. **MCA21 filing fee revision** → flag + update late fee computation
