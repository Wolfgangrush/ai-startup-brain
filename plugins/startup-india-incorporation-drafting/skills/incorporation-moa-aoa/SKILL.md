---
name: incorporation-moa-aoa
description: Draft Memorandum of Association and Articles of Association for an Indian private limited company. Compliant with Companies Act 2013 Sections 4 and 5, Schedule I Tables A-F, and Companies (Incorporation) Rules 2014. Produces .docx MoA and AoA with 4-state stamp duty cover note. Auto-fires on "draft incorporation moa aoa" or "draft moa aoa" or "incorporation documents".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# Incorporation MoA + AoA — Draft Skill

Extends: `skills/_startup_drafting_base/SKILL.md` (shared across all IN-startup plugins)

## Case-type metadata

```yaml
case_type_line: MEMORANDUM OF ASSOCIATION / ARTICLES OF ASSOCIATION
case_short_code: INC-MOA-AOA
statutory_anchors:
  - Companies Act 2013 (Sections 4, 5, 10A)
  - Companies Act 2013 Schedule I (Tables A, B, C, D, E, F)
  - Companies (Incorporation) Rules 2014
  - Indian Stamp Act 1899 (Article 10 + state schedules)
  - Information Technology Act 2000 (Section 3 — DSC)
jurisdiction: India
state_coverage: [Maharashtra, Karnataka, Delhi, Tamil Nadu]
company_type: Private Limited
```

## MoA clause structure (Section 4, Companies Act 2013)

The MoA must contain exactly 6 clauses in this order per Section 4(1):

### Clause I — Name Clause
```
The name of the Company is [PROPOSED NAME] PRIVATE LIMITED.
```
- The name must end with "Private Limited" (Section 4(1)(a)).
- The name must not be identical or too similar to an existing company or trademark per the Companies (Incorporation) Rules 2014 Rule 8.
- The Drafter inserts: `[DRAFTER NOTE: Name availability should be confirmed via MCA21 RUN (Reserve Unique Name) service before filing. As of draft time, the name [PROPOSED NAME] has not been verified against the MCA registry.]`

### Clause II — Registered Office Clause
```
The Registered Office of the Company will be situated in the State of [STATE].
```
- State must be one of: Maharashtra, Karnataka, Delhi, Tamil Nadu (v0.1) or other (v0.2).
- Full address is not in the MoA — it is filed separately in Form INC-22 within 30 days of incorporation.

### Clause III — Object Clause
The most scrutinised clause. Per Section 4(1)(c), the objects must be stated. The Drafting convention (post-2013 Act) is a single Object Clause without Main/Ancillary/Other split — but many professionals retain the tripartite structure for clarity and RoC acceptance. This plugin uses the tripartite structure:

```
(A) MAIN OBJECTS TO BE PURSUED BY THE COMPANY ON ITS INCORPORATION:
[Numbered list. Each object is one sentence. Specific. Verifiable.
No "and allied activities." No "or any other business."]

(B) OBJECTS ANCILLARY OR INCIDENTAL TO THE ATTAINMENT OF THE MAIN OBJECTS:
[Numbered list. Must be genuinely ancillary — not a backdoor to expand scope.]

(C) OTHER OBJECTS (NOT BEING MAIN OR ANCILLARY):
[Numbered list or "NOT APPLICABLE" if no other objects.]

PROVIDED THAT the Company shall not carry on any business or activity
which is prohibited by any law or regulation in force in India.
```

The Drafter enforces:
- Each main object is specific (e.g. "To develop and sell SaaS analytics software" not "To carry on business in technology").
- No catch-all phrases ("and allied activities," "any other business," "etc.").
- No objects that require RBI / SEBI / IRDA approval without flagging.

### Clause IV — Liability Clause
```
The liability of the members is limited, and each member is liable to
contribute to the assets of the Company, in the event of its being wound
up, such amount as may be required, not exceeding the amount, if any,
unpaid on the shares held by such member.
```
- Verbatim from Section 4(1)(d) for a company limited by shares. Public domain.

### Clause V — Capital Clause
```
The Authorised Share Capital of the Company is Rs. [AMOUNT]
(Rupees [AMOUNT IN WORDS]) divided into [NUMBER] Equity Shares of
Rs. [FACE VALUE] each, with power to increase or reduce the capital
in accordance with the provisions of the Companies Act 2013 and the
Articles of Association of the Company.
```
- The Drafter computes stamp duty based on authorised capital (ad valorem per state schedule).
- Minimum authorised capital: no statutory minimum for private limited since Companies (Amendment) Act 2015 removed the Rs. 1 lakh requirement. However, many professionals recommend Rs. 1,00,000 minimum for practical purposes.

### Clause VI — Subscription Clause
```
We, the several persons whose names and addresses are subscribed below,
are desirous of being formed into a Company in pursuance of this
Memorandum of Association, and we respectively agree to take the
number of shares in the capital of the Company set opposite our
respective names.

| S. No. | Name & Address | PAN | No. of Equity Shares Taken | Signature |
|--------|----------------|-----|----------------------------|-----------|
| 1      | [Name] [Address] | [PAN] | [Number] | [Signature placeholder] |
```
- Each subscriber must sign. Each subscriber must take at least 1 share.
- PAN is mandatory for Indian subscribers. Passport number for foreign subscribers.

---

## AoA structure (Section 5 + Schedule I Table F)

The AoA adopts Table F of Schedule I (model articles for company limited by shares) with customisations. The skill generates:

1. **Preliminary** — Table F, Clause 1: definitions. Short form names for the Act, the Company, the Board, the Directors.

2. **Share Capital** — Table F, Clauses 2-19. Share certificates, lien, calls, forfeiture, transfer, transmission. Customised: RoFR provision, drag-along cross-ref (if SHA plugin will later apply).

3. **General Meetings** — Table F, Clauses 20-26. Notice, quorum, chairman, voting.

4. **Board of Directors** — Table F, Clauses 27-42. Number of directors (minimum 2 for private limited), appointment, rotation, removal, remuneration, meetings, quorum, committees.

5. **Dividends and Reserves** — Table F, Clauses 43-47.

6. **Accounts and Audit** — Table F, Clauses 48-54.

7. **Winding Up** — Table F, Clauses 55-57.

8. **Miscellaneous** — Table F, Clauses 58-64. Seal, notices, indemnity.

Customisations inserted where the facts indicate:
- Founder director appointment (first directors named in AoA)
- Chairperson casting vote
- Alternate director provisions
- Board resolution by circulation
- Electronic voting

---

## Falsification triggers

1. **Companies Act amendment to Section 4 or 5** → re-validate MoA/AoA clause structure
2. **Schedule I Table F amendment** → re-validate AoA articles
3. **Companies (Incorporation) Rules amendment** → re-validate name availability rules, SPICe+ form
4. **Stamp Act schedule change** in any of 4 states → flag + re-compute (Article 10, ad valorem on authorised capital)
5. **MCA21 portal workflow change** → flag process guide currency
6. **RUN service / SPICe+ form revision** → flag + re-validate
