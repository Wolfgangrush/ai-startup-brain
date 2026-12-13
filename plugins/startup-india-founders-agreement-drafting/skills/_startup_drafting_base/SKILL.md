---
name: _startup_drafting_base
description: Universal drafting skeleton for Indian startup legal documents. Shared base referenced by every case-type skill across all 5 AI Startup Firm India plugins. Encodes formatting conventions, anti-pollution rules, Rule 36 firewall, stamp duty discipline, and statutory citation standards. Not auto-fired by user prompts; loaded via @-reference from case-type skills.
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Indian Startup Document — Universal Drafting Base

Every startup drafting skill in the wolfgang_rush IN-startup plugin family extends this base. It encodes the structural skeleton, formatting conventions, and anti-pollution rules common to all Indian startup legal documents.

## 1. Universal section order (every startup document)

A startup legal document produced under this base contains the following sections in this exact order. Case-type skills override individual section content; the order does not change.

1. **COVER PAGE** — Document title, parties, date, logo placeholder, stamp paper declaration.
2. **TABLE OF CONTENTS** — auto-generated from section headings.
3. **PARTY DETAILS** — full legal names, DIN/PAN (where applicable), registered addresses, email for notice delivery.
4. **RECITALS (WHEREAS clauses)** — factual background. Placeholders replaced at draft time from case-facts. Section 10A commencement declaration where company is post-incorporation.
5. **DEFINITIONS** — capitalised terms. Indian statutory cross-references where applicable (e.g. "Companies Act" means the Companies Act 2013).
6. **OPERATIVE CLAUSES** — the substantive terms. Ordered logically (equity → roles → IP → restrictions → exit → disputes → general).
7. **SCHEDULES / ANNEXURES** — Vesting Schedule, IP Asset Registry, Cap Table, Stamp Duty Cover Note.
8. **EXECUTION BLOCK** — signature lines for each party + witnesses. Date and place of execution. Stamp paper particulars (state, article, value, serial number).
9. **STAMP DUTY COVER NOTE** — per-state computation (4 states v0.1). Article reference. Value. Warning if undervalued.

---

## 2. Formatting conventions

Every .docx output under this base uses:

- **Paper:** A4 (210 × 297 mm)
- **Font:** Times New Roman 12 (body), Times New Roman 14 (headings), Times New Roman 10 (footnotes)
- **Line spacing:** 1.5 (body), 1.0 (schedules and tables)
- **Margins:** 2.54 cm (1 inch) all sides
- **Paragraph spacing:** 6 pt after
- **Page numbers:** bottom-centre, starting from page 1 (cover page unnumbered)
- **Headers/footers:** company name left, document title right (header); page number centre (footer)
- **Table borders:** 0.5 pt, black
- **Placeholder format:** `[Placeholder Name]` in bold grey — replaced at draft time. Never left in final output.

---

## 3. Statutory citation standard

Every statutory reference under this base follows the format:

```
<Act Name> <Year> (Section <Number>)
Example: Companies Act 2013 (Section 42)
Example: Arbitration and Conciliation Act 1996 (Section 12(5) read with Schedule VII)
```

- Use the **current short title** of the statute (not repealed titles unless transitional).
- For Rules: `<Parent Act> <Year> — <Rule Name> <Year> (Rule <Number>)`.
- For Forms: "Form <Form ID> under <Rule> of the <Statute>."
- Never cite a "leading textbook." Cite the statute directly.

---

## 4. Anti-pollution rules (inherited from wolfgang_rush _drafting_common)

1. **No AI-style markers.** No "Here is your agreement!", "I hope this helps!", "Certainly!", "Let me draft that for you." No conversational filler. The document starts at the Cover Page and ends at the Execution Block.

2. **No marketing language.** No "contact us", no "trusted by", no "industry-leading", no testimonials, no CTAs of any kind.

3. **No training-data prose.** Every clause is authored fresh from the facts + statute. No clause is reproduced verbatim from any template bank, law firm precedent, or commercial corpus. YC templates inform clause *selection* (what to include) but never supply clause *language* (how to phrase it).

4. **Placeholder discipline.** Every variable is `[Bracketed Placeholder]`. No placeholder is ever filled with a real person's name, real company, real date, or real identifying information. The plugin ships with placeholders.

5. **Statute-verbatim boundary.** Statutory text reproduced verbatim is enclosed in quotation marks and end-noted with the section reference. Short rule recitations (e.g. "as required by Section 10A of the Companies Act 2013") are not quoted.

6. **No fabricated citations.** Every case citation in the output must trace to a user-supplied source. The Drafter is constrained from generating case names from training memory. Case citations in Indian startup documents are rare (unlike litigation); where they appear (e.g. non-compete reasonableness), they must be user-supplied.

---

## 5. Rule 36 firewall (BCI compliance)

Every document produced under this base is:

- **Audience-neutral.** The document addresses "the parties" or "the founders." It never addresses "my client," "potential clients," or any audience that presupposes a solicitor-client relationship.
- **Solicitation-free.** No inducement to retain any advocate. No commercial offering. No "contact us for legal advice."
- **Advisory-clean.** The document is the artifact itself. It is not accompanied by explanatory notes that could be construed as legal advice to a non-client. The USAGE.md and README.md are technical documentation, not advisory.
- **MIT-free explicit.** The license grant is structural (MIT License for the code). It does not create an advocate-client relationship.

---

## 6. Stamp duty discipline (4 states v0.1)

Every document requiring stamp paper must include a Stamp Duty Cover Note.

**State coverage v0.1:** Maharashtra, Karnataka, Delhi, Tamil Nadu.

**Cover note format:**

```
STAMP DUTY PAYABLE

State: [Maharashtra / Karnataka / Delhi / Tamil Nadu]
Document type: [Founders' Agreement / IP Assignment Deed / Exit Deed / etc.]
Article: [Article reference from state Stamp Act]
Duty payable: Rs. [amount]
Stamp paper value: Rs. [denomination]
Serial number: [to be filled at purchase]

Note: Stamp duty computed per the [State] Stamp Act as in force on [date].
The user must verify the current rate before purchasing stamp paper.
v0.1 covers 4 states only. For other states, consult the state Stamp Act schedule.
```

If the document consideration exceeds Rs. 500,000, Article 5 (Agreement) may not apply — ad valorem duty may be payable per the state schedule. The stamp-duty-router agent (in the AI Startup Firm shell) resolves this.

---

## 7. Section 10A commencement declaration

Every document that references a post-incorporation company must include a Section 10A recital:

```
WHEREAS the Company has filed a declaration under Section 10A of the
Companies Act 2013 (Form INC-20A) within 180 days of incorporation, and
the Registrar of Companies has issued a Certificate of Commencement of
Business dated [DD.MM.YYYY].
```

If the company has NOT filed Section 10A (still within 180-day window), the recital reads:

```
WHEREAS the Company was incorporated on [DD.MM.YYYY] and is within the
180-day window prescribed under Section 10A of the Companies Act 2013
for filing of Form INC-20A (Certificate of Commencement of Business).
```

---

## 8. Arbitration clause standard

Every dispute resolution clause under this base follows the Arbitration and Conciliation Act 1996 pattern:

```
ARBITRATION

Any dispute, controversy, or claim arising out of or relating to this
Agreement, including its existence, validity, interpretation, performance,
breach, or termination, shall be referred to and finally resolved by
arbitration in accordance with the Arbitration and Conciliation Act 1996.

Seat of arbitration: [Mumbai / Bengaluru / Delhi / Chennai]
Language: English
Number of arbitrators: [1 / 3]
Appointment: [Party-appointed / Institution-appointed]

The arbitral tribunal shall give reasoned award. The award shall be final
and binding on the Parties.

The Parties agree that the arbitration shall be conducted in accordance
with the provisions of Section 12(5) read with Schedule VII of the
Arbitration and Conciliation Act 1996, and no person falling within any
category specified in Schedule VII shall be appointed as arbitrator.
```

---

## 9. Falsification triggers (common)

Every skill that extends this base must declare its own falsification triggers. Common triggers:

- **Stamp Act schedule change** in any covered state → flag + re-compute
- **Arbitration Act amendment** → re-validate Section 12(5) + Schedule VII language
- **Companies Act amendment** to Section 56, Section 10A, or Schedule I → re-validate relevant clauses
- **Income Tax Act amendment** to Section 17(2)(vi) → re-validate perquisite tax treatment
- **BCI Rule 36 amendment** → re-audit all plugin output for compliance

---

## 10. Voice

- **Laconic.** No surplus words. Every clause earns its place.
- **Technically precise.** Statutory language is used correctly. "Notwithstanding" means one thing; "subject to" means another.
- **Plain English.** No "said," "aforesaid," "hereinbefore," "whereof." Modern Indian contract English.
- **Active voice.** "Each Founder assigns" not "It is hereby agreed that each Founder shall assign."

---

*_startup_drafting_base v0.1.0. All 5 AI Startup Firm India plugins extend this base.*
