"""
founder_ip_protection MCP tool — v0.1.

Returns founder IP-protection guidance (trademark, copyright, provisional patent,
trade secret, NDA) for a jurisdiction (IN default, US supported). Educational
IP-hygiene checklist content — NOT legal advice (Bar Council Rule 36 firewall).

India figures are web-verified (see docs/SOURCES-founder-ip-protection.md).
US figures are reel-sourced approximations flagged NEEDS VERIFY.

PROVENANCE: CITED for India fees/statutes; TRAINED/NEEDS VERIFY for US.
"""

from enum import Enum
from typing import Optional


class IPProtectionType(Enum):
    TRADEMARK = "TRADEMARK"
    COPYRIGHT = "COPYRIGHT"
    PROVISIONAL_PATENT = "PROVISIONAL_PATENT"
    TRADE_SECRET = "TRADE_SECRET"
    NDA = "NDA"


_DISCLAIMER = (
    "Educational information on IP-protection hygiene — not legal advice. "
    "Consult a qualified advocate / registered patent agent for your specific matter."
)


_ALIASES: dict[IPProtectionType, list[str]] = {
    IPProtectionType.TRADEMARK: [
        "trademark",
        "trade mark",
        "brand",
        "brand name",
        "logo",
        "mark",
        "tm",
    ],
    IPProtectionType.COPYRIGHT: [
        "copyright",
        "code",
        "source code",
        "software copyright",
        "expression",
        "content",
    ],
    IPProtectionType.PROVISIONAL_PATENT: [
        "provisional patent",
        "patent",
        "provisional",
        "process",
        "invention",
        "priority",
    ],
    IPProtectionType.TRADE_SECRET: [
        "trade secret",
        "secret",
        "algorithm",
        "know-how",
        "knowhow",
    ],
    IPProtectionType.NDA: [
        "nda",
        "non-disclosure",
        "nondisclosure",
        "confidentiality agreement",
        "confidentiality",
    ],
}


_DATA: dict[str, dict[IPProtectionType, dict]] = {
    "IN": {
        IPProtectionType.TRADEMARK: {
            # PROVENANCE: CITED: ipindia.gov.in (Trade Marks forms-and-official-fees)
            "name": "Trademark registration",
            "protects": "Your brand name, logo, and mark — the identity customers recognise you by. Protects the brand, not the idea.",
            "statute": "Trade Marks Act 1999 (India) — Form TM-A",
            "cost": "₹4,500 per class (e-filing) for an individual, DPIIT-recognised startup, or Udyam/MSME small enterprise; ₹9,000 per class otherwise",
            "priority_window": "Rights build from the date of first use and the date of application; registration follows examination, publication, and a 4-month opposition window",
            "key_steps": [
                "Run a trademark public-search for conflicting marks before you file",
                "File TM-A in the correct class(es) under the right applicant name (startup/MSME to keep the fee concession)",
                "Use the ™ symbol from first use; use ® only after registration is granted",
                "Keep dated evidence of first commercial use of the mark",
            ],
            "pitfall": "Filing in the wrong applicant name loses the startup/MSME fee concession and can weaken the mark",
            "provenance": "CITED: ipindia.gov.in — Trade Marks forms-and-official-fees (verified 2026-07-10)",
        },
        IPProtectionType.COPYRIGHT: {
            # PROVENANCE: CITED: copyright.gov.in (Form XIV, Copyright Rules 2013)
            "name": "Copyright registration",
            "protects": "Your code, written content, and designs — the expression of an idea, not the idea itself",
            "statute": "Copyright Act 1957 (India); software is a 'literary work'; Form XIV under the Copyright Rules 2013",
            "cost": "₹500 per work (individual) / ₹2,000 (company or other). Copyright subsists automatically on creation — registration is evidentiary, not constitutive",
            "priority_window": "Protection exists from the moment of creation; registration adds court-admissible, prima-facie proof of ownership",
            "key_steps": [
                "Copyright already exists automatically — register software (Form XIV) to get court-admissible proof",
                "For software, file source code and object code as required by Rule 70(5)",
                "Keep dated commit history and authorship records",
                "Mark works © with the year and owner name",
            ],
            "pitfall": "Assuming you must register to hold rights — you don't; but without registration, proving ownership in a dispute is far harder",
            "provenance": "CITED: copyright.gov.in — Form XIV / Copyright Rules 2013 (verified 2026-07-10)",
        },
        IPProtectionType.PROVISIONAL_PATENT: {
            # PROVENANCE: CITED: ipindia.gov.in (First Schedule of fees)
            "name": "Provisional patent application",
            "protects": "A novel technical process or invention — locks a priority date cheaply while you keep developing",
            "statute": "Patents Act 1970 (India) — Section 9 (provisional specification)",
            "cost": "₹1,600 (e-filing, natural person / startup); up to 80% Startup-India fee rebate for DPIIT-recognised startups",
            "priority_window": "12 months from the provisional filing to file the complete specification; the priority date is locked in the meantime",
            "key_steps": [
                "File a provisional specification under Section 9 to lock the priority date cheaply",
                "You then have 12 months to file the complete specification",
                "Do NOT publicly disclose the invention before filing — India follows absolute novelty",
                "Consider the Startup India 80% fee rebate and expedited examination",
            ],
            "pitfall": "Public disclosure — a demo, a pitch, a launch — before filing can destroy novelty; file the provisional first",
            "provenance": "CITED: ipindia.gov.in — First Schedule of patent fees (verified 2026-07-10)",
        },
        IPProtectionType.TRADE_SECRET: {
            # PROVENANCE: TRAINED (Indian common-law breach of confidence)
            "name": "Trade secret",
            "protects": "Confidential business information that gives you an edge — algorithms, sourcing relationships, pricing model, acquisition process",
            "statute": "India has NO dedicated trade-secrets statute — protection is via contract (NDA) plus common-law breach of confidence and equity (narrowly, s.72 IT Act 2000)",
            "cost": "Free — no filing, no registry, no fee",
            "priority_window": "Protection lasts as long as secrecy is actively maintained; it ends the moment the information is freely disclosed",
            "key_steps": [
                "Make the other party sign an NDA before they access the information",
                "Limit internal visibility to need-to-know",
                "Mark documents 'Confidential' and keep a written confidentiality policy",
                "Log who accessed what and when",
            ],
            "pitfall": "Free disclosure without a confidentiality obligation destroys the secret instantly — there is no registry to fall back on",
            "provenance": "TRAINED: settled Indian common-law breach-of-confidence doctrine + reel-sourced principle",
        },
        IPProtectionType.NDA: {
            # PROVENANCE: TRAINED (Indian Contract Act 1872, s.27)
            "name": "Non-disclosure agreement (NDA)",
            "protects": "The contractual mechanism that makes a trade secret enforceable",
            "statute": "Indian Contract Act 1872 — enforceable confidentiality covenant (note s.27 limits on post-term non-compete)",
            "cost": "Free — a one-page NDA",
            "priority_window": "Binds from signature; a survival clause can extend confidentiality beyond the engagement",
            "key_steps": [
                "Every new hire, contractor, or adviser signs a one-page NDA BEFORE the first real conversation",
                "Define 'Confidential Information' precisely",
                "Include a survival clause (for example, 24 months post-term)",
                "Keep the NDA mutual only where the exchange is genuinely reciprocal",
            ],
            "pitfall": "s.27 of the Contract Act 1872 voids an overbroad post-employment non-compete — keep the NDA to confidentiality, not a disguised non-compete",
            "provenance": "TRAINED: Indian Contract Act 1872, s.27 — ties to the product's NDA drafting plugin",
        },
    },
    "US": {
        IPProtectionType.TRADEMARK: {
            # PROVENANCE: TRAINED — reel-sourced approx, NEEDS VERIFY
            "name": "Trademark registration",
            "protects": "Your brand name, logo, and mark — the brand identity, not the idea",
            "statute": "United States — Lanham Act; USPTO (TEAS)",
            "cost": "~$250–$350 per class (TEAS) — approximate, NEEDS VERIFY",
            "priority_window": "Rights build from first use in commerce; federal registration strengthens and nationalises them",
            "key_steps": [
                "Clear the mark against the USPTO register first",
                "File through TEAS in the correct class(es)",
                "Use ™ from first use; ® only after registration",
                "Keep dated evidence of first use in commerce",
            ],
            "pitfall": "Skipping a clearance search risks a conflict that forces a costly rebrand later",
            "provenance": "TRAINED — reel-sourced US approximation; NEEDS VERIFY against uspto.gov before any US-facing ship",
        },
        IPProtectionType.COPYRIGHT: {
            # PROVENANCE: TRAINED — reel-sourced approx, NEEDS VERIFY
            "name": "Copyright registration",
            "protects": "Your code and written expression — the expression, not the idea",
            "statute": "United States — 17 U.S.C.; US Copyright Office",
            "cost": "~$45–$65 registration — approximate, NEEDS VERIFY. Copyright subsists automatically on creation",
            "priority_window": "Protection exists from creation; timely registration unlocks statutory damages and attorney's fees",
            "key_steps": [
                "Copyright exists automatically — register to unlock statutory damages",
                "Register software with the Copyright Office",
                "Keep dated authorship and commit records",
                "Mark works © with year and owner",
            ],
            "pitfall": "Waiting to register past the statutory window can forfeit statutory damages and fee recovery",
            "provenance": "TRAINED — reel-sourced US approximation; NEEDS VERIFY against copyright.gov before any US-facing ship",
        },
        IPProtectionType.PROVISIONAL_PATENT: {
            # PROVENANCE: TRAINED — reel-sourced approx, NEEDS VERIFY
            "name": "Provisional patent application",
            "protects": "A novel process or invention — locks a priority date while you develop it",
            "statute": "United States — 35 U.S.C. §111(b); USPTO provisional application",
            "cost": "~$60 (micro entity) / ~$130 (small entity) / ~$300 (large entity) — approximate, NEEDS VERIFY",
            "priority_window": "12 months from the provisional filing to file the non-provisional; the priority date is locked in the meantime",
            "key_steps": [
                "File a provisional application to lock the priority date cheaply",
                "You then have 12 months to file the non-provisional",
                "Avoid enabling public disclosure that starts other clocks",
                "Claim the correct entity size (micro/small) to cut the fee",
            ],
            "pitfall": "Letting the 12-month window lapse forfeits the provisional priority date entirely",
            "provenance": "TRAINED — reel-sourced US approximation ('~$300' from the source reel); NEEDS VERIFY against uspto.gov",
        },
        IPProtectionType.TRADE_SECRET: {
            # PROVENANCE: TRAINED — reel-sourced
            "name": "Trade secret",
            "protects": "Confidential business information that gives you an edge — algorithms, sourcing, pricing, process",
            "statute": "United States — Defend Trade Secrets Act 2016 + state Uniform Trade Secrets Act",
            "cost": "Free — no filing, no registry",
            "priority_window": "Protection lasts as long as reasonable secrecy measures are maintained; ends on free disclosure",
            "key_steps": [
                "Sign an NDA before anyone accesses the information",
                "Limit access to need-to-know",
                "Mark and store material as confidential",
                "Document your reasonable secrecy measures (they are the legal test)",
            ],
            "pitfall": "Free disclosure without a confidentiality obligation destroys the secret — courts require reasonable secrecy measures",
            "provenance": "TRAINED — DTSA 2016 + state UTSA",
        },
        IPProtectionType.NDA: {
            # PROVENANCE: TRAINED — reel-sourced
            "name": "Non-disclosure agreement (NDA)",
            "protects": "The contractual mechanism that makes a trade secret enforceable",
            "statute": "United States — common-law contract (state law)",
            "cost": "Free — a one-page NDA",
            "priority_window": "Binds from signature; a survival clause extends confidentiality beyond the engagement",
            "key_steps": [
                "Every new hire, contractor, or adviser signs a one-page NDA BEFORE the first real conversation",
                "Define 'Confidential Information' precisely",
                "Include a survival clause",
                "Check state-law limits on non-compete scope",
            ],
            "pitfall": "An NDA that overreaches into an unenforceable non-compete can be struck under state law",
            "provenance": "TRAINED — common-law contract; reel-sourced principle",
        },
    },
}


def _normalise_jurisdiction(jurisdiction: str) -> Optional[str]:
    j = jurisdiction.strip().lower()
    if j in {"in", "india"}:
        return "IN"
    if j in {"us", "usa", "united states"}:
        return "US"
    return None


def _fuzzy_match(query: str) -> Optional[IPProtectionType]:
    q = query.lower().strip()
    if not q:
        return None
    for pt in IPProtectionType:
        for alias in _ALIASES[pt]:
            if q == alias or q in alias or alias in q:
                return pt
    return None


def founder_ip_protection(protection_type: str, jurisdiction: str = "IN") -> dict:
    if not isinstance(protection_type, str):
        return {"found": False, "error": "protection_type must be a string"}

    norm_jur = _normalise_jurisdiction(jurisdiction)
    if norm_jur is None:
        return {
            "found": False,
            "query": protection_type,
            "jurisdiction": jurisdiction,
            "note": "unsupported jurisdiction",
        }

    match = _fuzzy_match(protection_type)
    if match is None:
        return {
            "found": False,
            "query": protection_type,
            "jurisdiction": norm_jur,
        }

    record = _DATA[norm_jur][match]
    return {
        "found": True,
        "protection_type": match.name,
        "jurisdiction": norm_jur,
        "name": record["name"],
        "protects": record["protects"],
        "statute": record["statute"],
        "cost": record["cost"],
        "priority_window": record["priority_window"],
        "key_steps": list(record["key_steps"]),
        "pitfall": record["pitfall"],
        "provenance": record["provenance"],
        "disclaimer": _DISCLAIMER,
    }


def list_ip_protections(jurisdiction: str = "IN") -> dict:
    norm_jur = _normalise_jurisdiction(jurisdiction)
    types = [pt.name for pt in IPProtectionType]
    if norm_jur is None:
        return {
            "jurisdiction": jurisdiction,
            "count": 0,
            "protection_types": [],
        }
    return {
        "jurisdiction": norm_jur,
        "count": 5,
        "protection_types": types,
    }
