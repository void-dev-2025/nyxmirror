from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse


class MirrorError(RuntimeError):
    """Raised when a mirror operation fails."""


@dataclass(frozen=True)
class MirrorResult:
    repo: str
    path: Path
    action: str  # "cloned" | "updated"


def repo_name_from_url(url: str) -> str:
    """Extract a repository name from a git URL or owner/repo slug."""
    value = url.strip().rstrip("/")
    if not value:
        raise MirrorError("repository URL is empty")

    # Handle scp-like SSH form: git@github.com:owner/repo.git
    if ":" in value and "://" not in value:
        value = value.split(":", 1)[1]
    else:
        parsed = urlparse(value)
        if parsed.path:
            value = parsed.path

    name = Path(value).name
    if name.endswith(".git"):
        name = name[:-4]
    if not name:
        raise MirrorError(f"could not determine repository name from: {url}")
    return name


def _run_git(args: list[str], cwd: Path | None = None) -> None:
    cmd = ["git", *args]
    proc = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()
        where = f" (in {cwd})" if cwd else ""
        raise MirrorError(f"{' '.join(cmd)} failed{where}: {detail}")


def is_git_repo(path: Path) -> bool:
    return (path / ".git").exists() or (path / "HEAD").exists() and (path / "refs").exists()


def mirror_repo(source: str, dest_root: Path, *, mirror: bool = True) -> MirrorResult:
    """Clone or update a repository mirror under dest_root."""
    dest_root.mkdir(parents=True, exist_ok=True)
    name = repo_name_from_url(source)
    target = dest_root / f"{name}.git" if mirror else dest_root / name

    if target.exists():
        if not is_git_repo(target):
            raise MirrorError(f"target exists but is not a git repo: {target}")
        if mirror:
            _run_git(["remote", "update", "--prune"], cwd=target)
        else:
            _run_git(["fetch", "--all", "--prune", "--tags"], cwd=target)
        return MirrorResult(repo=name, path=target, action="updated")

    clone_args = ["clone"]
    if mirror:
        clone_args.append("--mirror")
    clone_args.extend([source, str(target)])
    _run_git(clone_args)
    return MirrorResult(repo=name, path=target, action="cloned")
