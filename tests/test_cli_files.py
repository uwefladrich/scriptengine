"""Tests for se.cli.script_files context population."""

from scriptengine.cli import se


def test_se_cli_script_files_in_context(tmp_path, monkeypatch):
    """Ensure se.main() exposes the CLI script list under se.cli.script_files."""
    s1 = tmp_path / "cfg.yml"
    s2 = tmp_path / "run.yml"
    out = tmp_path / "out.txt"
    s1.write_text("- base.context:\n    greeting: hello\n")

    # Keep the Jinja braces literal: the expression is rendered by ScriptEngine.
    script_list = '{{se.cli.script_files|join(",")}}'
    command = f'echo "{{{{greeting}}}} {script_list}" > {out}'
    s2.write_text(
        "- base.command:\n"
        "    name: sh\n"
        f"    args: ['-c', '{command}']\n"
    )

    monkeypatch.setattr("sys.argv", ["se", str(s1), str(s2)])
    se.main()

    assert out.read_text().strip() == f"hello {s1},{s2}"
