"""Acceptance tests for Residue Disclosure + Audit Log (v0.1.2).
This layer must satisfy ALL of these, plus the pre-existing suite.
Locks the two-promise reconciliation: residue is surfaced, but the on-disk audit log
contains NO raw PII (only sha256 hashes + counts)."""

import json
import re


from startupbrain.pseudonymisation import PseudonymisationGateway


# ── Feature A: detect_residue ────────────────────────────────────────────────
def test_detect_residue_flags_unanchored_name():
    gw = PseudonymisationGateway()
    # No honorific, no legal anchor -> current sanitize misses it -> must show as residue.
    clean, _ = gw.sanitize("Please also contact Sarah Bennett about the exhibits.")
    residue = gw.detect_residue(clean)
    assert any("Sarah Bennett" == r for r in residue), residue


def test_detect_residue_ignores_placeholders_and_common_words():
    gw = PseudonymisationGateway()
    text = "The [PERSON_1] matter is before the Supreme Court in New York."
    residue = gw.detect_residue(text)
    assert "[PERSON_1]" not in residue
    assert "Supreme Court" not in residue
    assert "New York" not in residue


# ── Feature B: sanitize_with_disclosure ──────────────────────────────────────
def test_sanitize_with_disclosure_shape():
    gw = PseudonymisationGateway()
    clean, tmap, disc = gw.sanitize_with_disclosure(
        "Draft for my client Maria Gonzalez; also contact Sarah Bennett."
    )
    assert "Maria Gonzalez" not in clean  # anchored name masked
    assert isinstance(disc["masked_counts"], dict)
    assert disc["masked_counts"].get("PERSON", 0) >= 1
    assert "Sarah Bennett" in disc["residue"]  # un-anchored name surfaced as residue
    # hashes are 16-char hex and are NOT the raw text
    for raw, h in zip(disc["residue"], disc["residue_hashes"]):
        assert re.fullmatch(r"[0-9a-f]{16}", h)
        assert raw != h


def test_sanitize_signature_unchanged_backcompat():
    gw = PseudonymisationGateway()
    out = gw.sanitize("Mr. John Smith filed.")  # must still be a 2-tuple
    assert isinstance(out, tuple) and len(out) == 2


# ── Feature C: write_audit (PII-FREE on disk) ────────────────────────────────
def test_write_audit_is_pii_free(tmp_path):
    from startupbrain.pseudonymisation_audit import write_audit

    disc = {
        "masked_counts": {"PERSON": 2, "SSN": 1},
        "residue": ["Sarah Bennett"],
        "residue_hashes": ["deadbeefdeadbeef"],
        "residue_lengths": [13],
    }
    path = write_audit(
        disc, model="test-model", base_url="https://api.example.test/v1", config_dir=str(tmp_path)
    )
    assert path is not None
    content = open(path).read()
    # CRITICAL: raw PII must NOT be on disk; only the hash.
    assert "Sarah Bennett" not in content
    assert "deadbeefdeadbeef" in content
    rec = json.loads(content.strip().splitlines()[-1])
    assert rec["masked_counts"]["PERSON"] == 2
    assert rec["residue_count"] == 1
    # host only, no full URL path / key
    assert rec["base_url_host"] == "api.example.test"


def test_write_audit_swallows_io_errors():
    from startupbrain.pseudonymisation_audit import write_audit

    # An unwritable config dir must yield None, never raise.
    out = write_audit(
        {"masked_counts": {}, "residue": [], "residue_hashes": [], "residue_lengths": []},
        model="m",
        base_url="https://x.test",
        config_dir="/proc/nonexistent_ro_dir_xyz",
    )
    assert out is None


# ── Feature D: llm.complete wiring (mocked network) ──────────────────────────
