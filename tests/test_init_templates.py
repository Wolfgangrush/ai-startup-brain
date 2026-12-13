"""`ai-startup-brain init` seeds instructions for both Claude Code (CLAUDE.md) and Codex (AGENTS.md)."""

from startupbrain import cli


def test_init_seeds_claude_and_agents_md(tmp_path):
    cli._copy_claude_md_template(tmp_path)
    assert (tmp_path / "CLAUDE.md").exists()
    agents = tmp_path / "AGENTS.md"
    assert agents.exists()
    text = agents.read_text(encoding="utf-8")
    assert "ai-startup-brain search" in text
    assert "<FIRM_NAME>" not in text


def test_existing_agents_md_is_preserved(tmp_path):
    (tmp_path / "AGENTS.md").write_text("my own rules", encoding="utf-8")
    cli._copy_claude_md_template(tmp_path)
    assert (tmp_path / "AGENTS.md").read_text(encoding="utf-8") == "my own rules"
    assert (tmp_path / "CLAUDE.md").exists()
