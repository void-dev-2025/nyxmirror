from nyxmirror.cli import main


def test_name_command(capsys):
    code = main(["name", "https://github.com/owner/repo.git"])
    out = capsys.readouterr().out.strip()
    assert code == 0
    assert out == "repo"


def test_version_flag(capsys):
    # argparse --version exits via SystemExit
    import pytest

    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "nyxmirror" in out
