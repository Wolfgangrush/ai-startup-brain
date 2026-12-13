# SOURCES — founder_ip_protection module (v0.1)

Web-verified 2026-07-10 (per the product's KNOWLEDGE_PROVENANCE discipline and the
project's web-verify-before-legal-content policy). Every India fee/statute figure
encoded in `startupbrain/mcp_tools/ip_protection.py` traces to a source below. US
figures are reel-sourced approximations flagged `NEEDS VERIFY`.

Origin of the content: two founder short-form reels on early-stage IP protection.
The reels are US-framed; this module re-authors the *principles* onto verified
Indian statute + fees. The reel scripts themselves are NOT reproduced in the product.

## India (IN) — CITED

| Protection | Figure | Statute | Source |
|---|---|---|---|
| Provisional patent | ₹1,600 e-filing (natural person / startup); up to 80% Startup-India rebate for DPIIT startups | Patents Act 1970, **Section 9** (provisional specification); 12-month window to file complete specification | ipindia.gov.in — First Schedule of fees (Schedule_1.pdf); corroborated by ssrana.in, patentfilingcost.com |
| Trademark | ₹4,500 per class e-filing (individual / DPIIT-startup / Udyam-MSME); ₹9,000 per class otherwise | Trade Marks Act 1999 — Form TM-A | ipindia.gov.in — Trade Marks forms-and-official-fees; corroborated by intepat.com, tatanexarc.com |
| Copyright | ₹500 per work (individual) / ₹2,000 (company or other). Copyright **subsists automatically on creation** — registration is evidentiary, not constitutive. Software = "literary work"; source + object code filed per Rule 70(5) | Copyright Act 1957; Copyright Rules 2013, Form XIV | copyright.gov.in — Form XIV / Copyright Rules 2013; corroborated by incorpx.io, prosolllaw.com |
| Trade secret | Free — no filing, no registry. India has **no dedicated trade-secrets statute**; protection = contract (NDA) + common-law breach of confidence + equity (narrowly s.72 IT Act 2000) | (no statute) | TRAINED — settled Indian common-law breach-of-confidence doctrine |
| NDA | Free (one-page instrument). Enforceable confidentiality covenant; **s.27 Contract Act 1872** voids overbroad post-term non-competes | Indian Contract Act 1872 | TRAINED — Contract Act 1872, s.27 |

## United States (US) — TRAINED / reel-sourced · NEEDS VERIFY before any US-facing ship

| Protection | Figure (approx) | Regime |
|---|---|---|
| Provisional patent | ~$60 micro / ~$130 small / ~$300 large entity; 12-month priority | USPTO; 35 U.S.C. §111(b) |
| Trademark | ~$250–$350 per class (TEAS) | USPTO; Lanham Act |
| Copyright | ~$45–$65 registration; © subsists automatically | US Copyright Office; 17 U.S.C. |
| Trade secret | Free | Defend Trade Secrets Act 2016 + state UTSA |
| NDA | Free | common-law contract |

## Guardrails baked into the module
- **Bar Council Rule 36 firewall**: every record carries a `disclaimer` — educational
  IP-hygiene information, *not* legal advice. The tool never tells a founder what to do
  in their specific matter; it surfaces the framework.
- **Provenance tags** in code: `# PROVENANCE: CITED:<source>` for verified India figures,
  `# PROVENANCE: TRAINED — NEEDS VERIFY` for US approximations.
- The module is **jurisdiction-parameterized** so the same structure localizes to the
  rest of the country-brain fleet (UK/EU/SG/AU/Dubai) without a rewrite.
