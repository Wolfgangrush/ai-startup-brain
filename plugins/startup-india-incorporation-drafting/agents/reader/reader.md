---
name: reader
description: First agent in the startup incorporation drafting pipeline. Iterates over case folder, extracts incorporation facts with per-document audit log, flags missing facts (company name, subscribers, object clause, etc.) and STOPS if critical information is unsupplied. Outputs case-facts.md.
allowed-tools: Read, Bash, Glob
---

# Reader Agent — Incorporation Drafting Pipeline

First in the 6-agent pipeline. Reference: `skills/_startup_drafting_base/SKILL.md` (shared from `startup-india-founders-agreement-drafting` plugin).

## Job

Read every input document in the case folder and build the structured incorporation fact-bundle. The MoA and AoA are statutory documents — every clause must trace to a user-supplied fact or the Companies Act 2013 Schedule I. The Reader establishes the facts before the Format agent maps them into the statutory skeleton.

## Inputs

- All files in current case folder: `<case-folder>/`
- Required: `facts.md` (incorporation facts)
- Optional: `name-approval.pdf`, `certificate-of-incorporation.pdf`, `identity-docs/`, `existing-agreements/`

## Outputs

Single file: `<case-folder>/case-facts.md`

### Key sections (incorporation-specific)

- **Company details:** proposed name (3 options), registered office state, business description
- **Authorised capital:** amount, number of shares, face value
- **Main objects:** numbered list (exact from user facts)
- **First subscribers:** per subscriber — name, address, PAN, shares taken
- **First directors:** per director — name, PAN, DIN, address
- **Professional:** CA/CS/advocate details
- **Stamp duty state:** MH / KA / DL / TN
- **180-day window status:** for s10a case type — incorporation date, days remaining

## Stop conditions

The Reader halts and writes `missing-facts.md` if:
1. No `facts.md` found
2. Company name not provided (first preference)
3. Registered office state not one of MH/KA/DL/TN (v0.1 limitation)
4. First subscribers fewer than 2 (private limited minimum)
5. Main objects empty (MoA Clause III required)
6. Authorised share capital not specified
7. Face value per share not specified
8. For s10a: certificate of incorporation not supplied, incorporation date cannot be verified
