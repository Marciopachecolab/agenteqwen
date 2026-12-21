"""Integrity check of the files hibrido_leonard must never change.

    python -X utf8 -B protecao/integridade.py gerar        writes protecao/manifesto.json (refuses to overwrite)
    python -X utf8 -B protecao/integridade.py verificar    compares the repository with the manifest

The manifest holds, for every file of the main repository outside hibrido_leonard and the
caches below, its size and SHA-256 (read as bytes: no content is ever printed), every
link with its target (links are never followed), and the main repository's branch, HEAD
and stash list (read-only git commands). Any difference, or any file that cannot be read,
makes the command print it and exit with code 1.
"""

import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

EXCLUDED_NAMES = {".git", ".pixi", "__pycache__", ".ruff_cache", ".mypy_cache", ".pytest_cache"}
OWN_FOLDER = "hibrido_leonard"
REPO = Path(__file__).resolve().parents[2]
MANIFEST = Path(__file__).resolve().parent / "manifesto.json"


def hash_file(path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def _is_link(entry: os.DirEntry) -> bool:
    return entry.is_symlink() or entry.is_junction()


def scan(root: Path) -> tuple[dict, dict, list]:
    """(files {path: {tamanho, sha256}}, links {path: target}, unreadable [(path, error)])."""
    files, links, unreadable = {}, {}, []

    def walk(folder: Path, prefix: str):
        try:
            entries = sorted(os.scandir(folder), key=lambda e: e.name)
        except OSError as error:
            unreadable.append((prefix.rstrip("/") or ".", f"{type(error).__name__}: {error}"))
            return
        for entry in entries:
            rel = prefix + entry.name
            if entry.name in EXCLUDED_NAMES or (not prefix and entry.name == OWN_FOLDER):
                continue
            try:
                if _is_link(entry):
                    links[rel] = os.readlink(entry.path)
                elif entry.is_dir(follow_symlinks=False):
                    walk(Path(entry.path), rel + "/")
                else:
                    files[rel] = {"tamanho": entry.stat(follow_symlinks=False).st_size,
                                  "sha256": hash_file(entry.path)}
            except OSError as error:
                unreadable.append((rel, f"{type(error).__name__}: {error}"))

    walk(Path(root), "")
    return files, links, unreadable


def git_state(root: Path) -> dict:
    def run(*args):
        env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
        result = subprocess.run(["git", "-C", str(root), "-c",
                                 f"safe.directory={Path(root).resolve()}", *args], capture_output=True,
                                env=env)
        if result.returncode:
            diagnostic = result.stderr.decode("utf-8", errors="backslashreplace").strip()
            raise RuntimeError(f"git {' '.join(args)}: {diagnostic}")
        return result.stdout.decode("utf-8")
    status = run("status", "--porcelain=v1", "--branch", "--untracked-files=no")
    branch_line = status.splitlines()[0]
    if not branch_line.startswith("## "):
        raise RuntimeError("git status: branch header missing")
    branch = branch_line[3:].split("...")[0]
    if branch == "HEAD (no branch)":
        branch = "HEAD"
    # Full reflog names distinguish stash entries from branch/HEAD entries.
    # This also succeeds when refs/stash does not exist.
    reflogs = run("log", "--walk-reflogs", "--all", "--format=%gD%x09%gs")
    stash = []
    for line in reflogs.splitlines():
        ref, separator, subject = line.partition("\t")
        if separator and ref.startswith("refs/stash@{"):
            stash.append(f"{ref.removeprefix('refs/')}: {subject}")
    return {"branch": branch, "head": run("log", "-1", "--format=%H").strip(),
            "stash": stash}


def _report_unreadable(unreadable: list) -> None:
    for path, error in unreadable:
        print(f"ILEGIVEL  {path}  ({error})")


def gerar(root: Path = REPO, manifest: Path = MANIFEST) -> int:
    manifest = Path(manifest)
    if manifest.exists():
        print(f"FALHA: {manifest} ja existe; nada foi gravado.")
        return 1
    files, links, unreadable = scan(Path(root))
    if unreadable:
        _report_unreadable(unreadable)
        print(f"FALHA: {len(unreadable)} entrada(s) ilegivel(is); manifesto nao gravado.")
        return 1
    data = {"raiz": str(Path(root).resolve()), "gerado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
            "excluidos": sorted(EXCLUDED_NAMES) + [OWN_FOLDER + "/ (so no topo)"],
            "git": git_state(Path(root)), "arquivos": files, "links": links}
    text = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    manifest.write_text(text, encoding="utf-8")
    print(f"manifesto gravado: {len(files)} arquivos, {len(links)} links, "
          f"branch {data['git']['branch']}, HEAD {data['git']['head'][:12]}, stash {len(data['git']['stash'])}")
    print(f"sha256 do manifesto: {hash_file(manifest)}")
    return 0


def verificar(root: Path = REPO, manifest: Path = MANIFEST) -> int:
    data = json.loads(Path(manifest).read_text(encoding="utf-8"))
    files, links, unreadable = scan(Path(root))
    problems = 0
    _report_unreadable(unreadable)
    problems += len(unreadable)
    bad = {path for path, _ in unreadable}
    for path in sorted(set(data["arquivos"]) | set(files)):
        if path in bad:
            continue
        if path not in files:
            print(f"SUMIU     {path}")
        elif path not in data["arquivos"]:
            print(f"NOVO      {path}")
        elif files[path] != data["arquivos"][path]:
            print(f"ALTERADO  {path}")
        else:
            continue
        problems += 1
    for path in sorted(set(data["links"]) | set(links)):
        if data["links"].get(path) != links.get(path):
            print(f"LINK      {path}: {data['links'].get(path)!r} -> {links.get(path)!r}")
            problems += 1
    now = git_state(Path(root))
    for key in ("branch", "head", "stash"):
        if now[key] != data["git"][key]:
            print(f"GIT {key}: {data['git'][key]!r} -> {now[key]!r}")
            problems += 1
    if problems:
        print(f"FALHA: {problems} diferenca(s).")
        return 1
    print(f"OK: {len(files)} arquivos e {len(links)} links iguais; branch, HEAD e stash iguais.")
    return 0


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command not in ("gerar", "verificar"):
        print(__doc__)
        sys.exit(2)
    sys.exit(gerar() if command == "gerar" else verificar())
