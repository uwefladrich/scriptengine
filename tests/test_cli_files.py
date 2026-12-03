"""Tests for se.cli.script_files context population."""

from scriptengine.cli import se


def test_se_cli_script_files_in_context(tmp_path, monkeypatch):
    """Ensure se.main() exposes the CLI script list under se.cli.script_files."""
    s1 = tmp_path / "cfg.yml"
    s2 = tmp_path / "run.yml"
    out = tmp_path / "out.txt"
    s1.write_text("- base.context:\n    greeting: hello\n")
    s2.write_text(
        f"- base.command:\n    name: sh\n    args: ['-c', 'echo \"{{{{greeting}}}} {{{{se.cli.script_files|join(\",\")}}}}\" > {out}']\n"
    )

    monkeypatch.setattr("sys.argv", ["se", str(s1), str(s2)])
    se.main()

    assert out.read_text().strip() == f"hello {s1},{s2}"
