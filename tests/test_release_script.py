"""scripts/release.sh tag against a throwaway repo and a local bare origin.

Nothing leaves the machine: the origin is a directory, global git config is
ignored, and signing is made to fail on purpose, so a run that gets through
every check stops at `git tag -s` and never pushes. Needs git-cliff, which
the script itself requires; skipped where it is not installed.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "release.sh"

pytestmark = pytest.mark.skipif(shutil.which("git-cliff") is None, reason="git-cliff not installed")

ENV = dict(
    os.environ,
    GIT_CONFIG_GLOBAL=os.devnull,
    GIT_CONFIG_NOSYSTEM="1",
    GIT_AUTHOR_NAME="t",
    GIT_AUTHOR_EMAIL="t@example.com",
    GIT_COMMITTER_NAME="t",
    GIT_COMMITTER_EMAIL="t@example.com",
)


def _git(repo, *args):
    subprocess.run(["git", *args], cwd=repo, env=ENV, check=True, capture_output=True)


def _repo(tmp_path, changelog: str) -> Path:
    origin, work = tmp_path / "origin.git", tmp_path / "work"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], env=ENV, check=True)
    subprocess.run(["git", "clone", "-q", str(origin), str(work)], env=ENV, check=True, capture_output=True)
    _git(work, "checkout", "-q", "-b", "main")
    _git(work, "config", "gpg.program", "false")  # signing fails: the run stops before any push
    _git(work, "commit", "-q", "--allow-empty", "-m", "feat(api): first")
    (work / "CHANGELOG.md").write_text(changelog)
    _git(work, "add", "CHANGELOG.md")
    _git(work, "commit", "-q", "-m", "chore(release): v1.0.0 (#1)")
    _git(work, "push", "-q", "origin", "main")
    return work


def _tag(work):
    return subprocess.run([str(SCRIPT), "tag", "1.0.0"], cwd=work, env=ENV, capture_output=True, text=True)


def test_a_large_changelog_still_reaches_the_signing_step(tmp_path):
    """louisville-open-data-boq: git show was piped into awk/grep -q, which
    stop reading early; past the pipe buffer git show died of SIGPIPE and
    pipefail ended the run (silently, or with a false 'has no 1.0.0 entry')."""
    filler = "".join(f"- old entry {i}: " + "x" * 60 + "\n" for i in range(3000))  # ~220 KB
    work = _repo(tmp_path, "# Changelog\n\n## [1.0.0] - 2026-12-23\n\n- feat(api): first\n\n## [0.9.0]\n\n" + filler)
    out = _tag(work)
    assert out.returncode not in (0, 141), out
    assert "has no 1.0.0 entry" not in out.stderr
    assert "gpg" in out.stderr.lower() or "sign" in out.stderr.lower(), out.stderr
    assert (
        b"v1.0.0"
        not in subprocess.run(["git", "ls-remote", "--tags", "origin"], cwd=work, env=ENV, capture_output=True).stdout
    )


def test_a_changelog_without_the_entry_is_still_refused(tmp_path):
    work = _repo(tmp_path, "# Changelog\n\n## [0.9.0]\n\n- older\n")
    out = _tag(work)
    assert out.returncode == 1 and "has no 1.0.0 entry" in out.stderr
