"""Tests of protecao/integridade.py, always on a temporary repository, never on the real one."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "protecao"))
import integridade  # noqa: E402


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=teste", "-c", "user.email=teste@example.invalid",
                    *args], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    (root / "pasta").mkdir(parents=True)
    (root / "a.txt").write_text("alfa", encoding="utf-8")
    (root / "pasta" / "b.txt").write_text("beta", encoding="utf-8")
    (root / "__pycache__").mkdir()
    (root / "__pycache__" / "x.pyc").write_bytes(b"cache")
    git(root, "init", "-q", "-b", "principal")
    git(root, "add", "a.txt", "pasta/b.txt")
    git(root, "commit", "-q", "-m", "inicio")
    return root


@pytest.fixture
def manifesto(tmp_path):
    return tmp_path / "manifesto.json"


def test_unchanged_tree_passes(repo, manifesto, capsys):
    assert integridade.gerar(repo, manifesto) == 0
    assert integridade.verificar(repo, manifesto) == 0
    assert "OK" in capsys.readouterr().out


def test_git_state_uses_only_authorized_read_commands(repo, monkeypatch):
    real_run = subprocess.run

    def read_only_run(args, **kwargs):
        assert args[3:5] == ["-c", f"safe.directory={repo.resolve()}"]
        assert args[5] in {"status", "log", "diff", "show"}
        assert kwargs.get("env", {}).get("GIT_OPTIONAL_LOCKS") == "0"
        return real_run(args, **kwargs)

    monkeypatch.setattr(subprocess, "run", read_only_run)
    state = integridade.git_state(repo)
    assert state["branch"] == "principal"
    assert len(state["head"]) == 40
    assert state["stash"] == []


def test_git_error_with_non_utf8_diagnostic_still_fails(repo, monkeypatch):
    def failed_run(*args, **kwargs):
        return subprocess.CompletedProcess(args[0], 128, b"", b"fatal: acesso inv\xe1lido")

    monkeypatch.setattr(subprocess, "run", failed_run)
    with pytest.raises(RuntimeError, match="git status"):
        integridade.git_state(repo)


def test_manifest_holds_files_and_git_state_but_not_caches(repo, manifesto):
    integridade.gerar(repo, manifesto)
    data = json.loads(manifesto.read_text(encoding="utf-8"))
    assert set(data["arquivos"]) == {"a.txt", "pasta/b.txt"}
    assert data["git"]["branch"] == "principal"
    assert len(data["git"]["head"]) == 40
    assert data["git"]["stash"] == []


def test_gerar_refuses_existing_manifest(repo, manifesto, capsys):
    manifesto.write_text("anterior", encoding="utf-8")
    assert integridade.gerar(repo, manifesto) == 1
    assert manifesto.read_text(encoding="utf-8") == "anterior"
    assert "ja existe" in capsys.readouterr().out


@pytest.mark.parametrize("change, kind", [
    (lambda r: (r / "a.txt").write_text("outro", encoding="utf-8"), "ALTERADO"),
    (lambda r: (r / "pasta" / "b.txt").unlink(), "SUMIU"),
    (lambda r: (r / "pasta" / "novo.txt").write_text("n", encoding="utf-8"), "NOVO"),
])
def test_file_changes_fail(repo, manifesto, capsys, change, kind):
    integridade.gerar(repo, manifesto)
    change(repo)
    assert integridade.verificar(repo, manifesto) == 1
    assert kind in capsys.readouterr().out


def test_new_commit_changes_head(repo, manifesto, capsys):
    integridade.gerar(repo, manifesto)
    git(repo, "commit", "-q", "--allow-empty", "-m", "outro")
    assert integridade.verificar(repo, manifesto) == 1
    assert "head" in capsys.readouterr().out


def test_branch_change_fails(repo, manifesto, capsys):
    integridade.gerar(repo, manifesto)
    git(repo, "checkout", "-q", "-b", "outra")
    assert integridade.verificar(repo, manifesto) == 1
    assert "branch" in capsys.readouterr().out


def test_new_stash_fails(repo, manifesto, capsys):
    integridade.gerar(repo, manifesto)
    (repo / "a.txt").write_text("mudanca", encoding="utf-8")
    git(repo, "stash", "-q")
    assert (repo / "a.txt").read_text(encoding="utf-8") == "alfa"  # only the stash list differs
    assert integridade.verificar(repo, manifesto) == 1
    assert "stash" in capsys.readouterr().out


def test_unreadable_file_fails_visibly(repo, manifesto, capsys, monkeypatch):
    real = integridade.hash_file

    def hash_file(path):
        if Path(path).name == "b.txt":
            raise PermissionError("acesso negado")
        return real(path)

    integridade.gerar(repo, manifesto)
    monkeypatch.setattr(integridade, "hash_file", hash_file)
    assert integridade.verificar(repo, manifesto) == 1
    out = capsys.readouterr().out
    assert "ILEGIVEL" in out and "pasta/b.txt" in out


def test_gerar_writes_nothing_when_a_file_is_unreadable(repo, manifesto, capsys, monkeypatch):
    def hash_file(path):
        raise PermissionError("acesso negado")

    monkeypatch.setattr(integridade, "hash_file", hash_file)
    assert integridade.gerar(repo, manifesto) == 1
    assert not manifesto.exists()
    assert "ILEGIVEL" in capsys.readouterr().out


@pytest.mark.skipif(sys.platform != "win32", reason="junction is a Windows link")
def test_directory_junction_is_recorded_not_followed(repo, manifesto, tmp_path):
    import _winapi
    outside = tmp_path / "fora"
    outside.mkdir()
    (outside / "segredo.txt").write_text("nao ler", encoding="utf-8")
    _winapi.CreateJunction(str(outside), str(repo / "juncao"))
    integridade.gerar(repo, manifesto)
    data = json.loads(manifesto.read_text(encoding="utf-8"))
    assert "juncao" in data["links"]
    assert not any(path.startswith("juncao/") for path in data["arquivos"])


def test_file_symlink_is_recorded_not_read(repo, manifesto, tmp_path, monkeypatch):
    outside = tmp_path / "alvo.txt"
    outside.write_text("nao ler", encoding="utf-8")
    try:
        os.symlink(outside, repo / "link.txt")
    except OSError as error:  # Windows without the symlink privilege
        pytest.skip(f"os.symlink indisponivel: {error}")
    read = []
    real = integridade.hash_file
    monkeypatch.setattr(integridade, "hash_file", lambda p: read.append(Path(p).name) or real(p))
    integridade.gerar(repo, manifesto)
    data = json.loads(manifesto.read_text(encoding="utf-8"))
    assert "link.txt" in data["links"] and "link.txt" not in data["arquivos"]
    assert "link.txt" not in read
