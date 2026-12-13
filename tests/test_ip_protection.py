"""Tests for founder_ip_protection MCP tool — v0.1.

Opus-owned contract (multi-model firewall): the model implements
startupbrain/mcp_tools/ip_protection.py to make every assertion below pass.
The India figures asserted here are web-verified against ipindia.gov.in and
copyright.gov.in (see docs/SOURCES-founder-ip-protection.md). Do NOT relax an
assertion to make a wrong implementation pass — fix the implementation.
"""

from startupbrain.mcp_tools.ip_protection import (
    founder_ip_protection,
    list_ip_protections,
)


# ---------------------------------------------------------------- India records


def test_india_trademark_exact():
    r = founder_ip_protection("trademark", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "TRADEMARK"
    assert r["jurisdiction"] == "IN"
    assert "Trade Marks Act 1999" in r["statute"]
    assert "4,500" in r["cost"]  # ₹4,500 per class — ipindia verified


def test_india_trademark_fuzzy_brand():
    r = founder_ip_protection("brand name", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "TRADEMARK"


def test_india_copyright_protects_expression_not_idea():
    r = founder_ip_protection("copyright", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "COPYRIGHT"
    assert "Copyright Act 1957" in r["statute"]
    # copyright subsists automatically; registration is evidentiary, not constitutive
    assert "500" in r["cost"]
    combined = (r["cost"] + " " + r["priority_window"] + " " + r["pitfall"]).lower()
    assert "automat" in combined or "eviden" in combined


def test_india_copyright_fuzzy_code():
    r = founder_ip_protection("code", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "COPYRIGHT"


def test_india_provisional_patent_priority_window():
    r = founder_ip_protection("provisional patent", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "PROVISIONAL_PATENT"
    assert "Patents Act 1970" in r["statute"]
    assert "9" in r["statute"]  # Section 9 provisional specification
    assert "12 months" in r["priority_window"]
    assert "1,600" in r["cost"]  # ₹1,600 e-filing — ipindia verified


def test_india_provisional_patent_fuzzy_patent():
    r = founder_ip_protection("patent", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "PROVISIONAL_PATENT"


def test_india_trade_secret_is_free_and_unregistered():
    r = founder_ip_protection("trade secret", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "TRADE_SECRET"
    assert "free" in r["cost"].lower()
    # India has no dedicated trade-secrets statute — protection is contract + common law
    assert "no" in r["statute"].lower() or "common" in r["statute"].lower()
    # dies on free disclosure — the core warning from the reel
    assert "disclos" in r["pitfall"].lower()


def test_india_nda_before_first_conversation():
    r = founder_ip_protection("nda", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "NDA"
    assert "Contract Act 1872" in r["statute"]
    steps_text = " ".join(r["key_steps"]).lower()
    assert "before" in steps_text  # NDA before the first real conversation


def test_india_nda_fuzzy_confidentiality():
    r = founder_ip_protection("confidentiality agreement", jurisdiction="IN")
    assert r["found"] is True
    assert r["protection_type"] == "NDA"


# ---------------------------------------------------------------- record shape


def test_every_india_record_is_well_formed():
    for t in ["trademark", "copyright", "provisional patent", "trade secret", "nda"]:
        r = founder_ip_protection(t, jurisdiction="IN")
        assert r["found"] is True
        assert isinstance(r["key_steps"], list) and len(r["key_steps"]) >= 3
        assert r["name"] and isinstance(r["name"], str)
        assert r["protects"] and isinstance(r["protects"], str)
        assert r["provenance"] and isinstance(r["provenance"], str)
        # Bar Council Rule 36 firewall: every record ships an educational-not-advice line
        assert r["disclaimer"]
        assert "not legal advice" in r["disclaimer"].lower()


def test_trademark_provenance_is_cited_to_ipindia():
    r = founder_ip_protection("trademark", jurisdiction="IN")
    assert "ipindia" in r["provenance"].lower()


# ---------------------------------------------------------------- jurisdiction


def test_us_jurisdiction_supported():
    r = founder_ip_protection("provisional patent", jurisdiction="US")
    assert r["found"] is True
    assert r["jurisdiction"] == "US"
    assert "12 month" in r["priority_window"].lower()


def test_jurisdiction_normalisation_india_aliases():
    for j in ["IN", "in", "india", "India"]:
        r = founder_ip_protection("trademark", jurisdiction=j)
        assert r["found"] is True
        assert r["jurisdiction"] == "IN"


def test_jurisdiction_normalisation_us_aliases():
    for j in ["US", "us", "usa", "United States"]:
        r = founder_ip_protection("trademark", jurisdiction=j)
        assert r["found"] is True
        assert r["jurisdiction"] == "US"


def test_jurisdiction_defaults_to_india():
    r = founder_ip_protection("trademark")
    assert r["found"] is True
    assert r["jurisdiction"] == "IN"


def test_unsupported_jurisdiction_not_found():
    r = founder_ip_protection("trademark", jurisdiction="UK")
    assert r["found"] is False


# ---------------------------------------------------------------- error paths


def test_unknown_protection_type_returns_not_found():
    r = founder_ip_protection("teleportation moat", jurisdiction="IN")
    assert r["found"] is False
    assert r["query"] == "teleportation moat"


def test_empty_string_not_found():
    r = founder_ip_protection("", jurisdiction="IN")
    assert r["found"] is False


def test_non_string_input_errors_gracefully():
    r = founder_ip_protection(12345, jurisdiction="IN")
    assert r["found"] is False
    assert "error" in r


# ---------------------------------------------------------------- listing


def test_list_ip_protections_india_has_five():
    r = list_ip_protections("IN")
    assert r["jurisdiction"] == "IN"
    assert r["count"] == 5
    for t in ["TRADEMARK", "COPYRIGHT", "PROVISIONAL_PATENT", "TRADE_SECRET", "NDA"]:
        assert t in r["protection_types"]


def test_list_ip_protections_defaults_to_india():
    r = list_ip_protections()
    assert r["jurisdiction"] == "IN"
    assert r["count"] == 5


def test_list_ip_protections_unsupported_jurisdiction_empty():
    r = list_ip_protections("UK")
    assert r["count"] == 0
    assert r["protection_types"] == []
