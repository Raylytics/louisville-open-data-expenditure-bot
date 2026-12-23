"""scripts/unreleased.sh against a throwaway git repo: it must name the
user-facing commits since the latest vX.Y.Z tag and stay silent when a
release covers them (deploy.sh prints its output after every deploy)."""

import os
import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "unreleased.sh"


def _git(repo, *args):
    env = dict(
        os.environ,
        GIT_AUTHOR_NAME="t",
        GIT_AUTHOR_EMAIL="t@example.com",
        GIT_COMMITTER_NAME="t",
        GIT_COMMITTER_EMAIL="t@example.com",
    )
    subprocess.run(
        ["git", "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args],
        cwd=repo,
        env=env,
        check=True,
        capture_output=True,
    )


def _commit(repo, subject):
    _git(repo, "commit", "-q", "--allow-empty", "-m", subject)


def _run(repo):
    out = subprocess.run([str(SCRIPT)], cwd=repo, capture_output=True, text=True, check=True)
    return out.stdout


def test_names_only_user_facing_commits_since_the_last_tag(tmp_path):
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "feat(api): shipped in 1.0.0")
    _git(tmp_path, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
    _commit(tmp_path, "fix(agent): keep totals in the cells (#27)")
    _commit(tmp_path, "build(deps): bump setup-uv (#28)")
    _commit(tmp_path, "docs: explain the release flow")
    _commit(tmp_path, "feat(ui): rate answers")
    _commit(tmp_path, "refactor(data)!: rename the summary tables")
    out = _run(tmp_path)
    assert out.splitlines()[0] == "3 change(s) since v1.0.0 are not in a release yet:"
    assert "  - fix(agent): keep totals in the cells (#27)" in out
    assert "  - feat(ui): rate answers" in out
    assert "  - refactor(data)!: rename the summary tables" in out
    assert "build(deps)" not in out and "docs:" not in out
    assert "shipped in 1.0.0" not in out


def test_a_breaking_change_footer_counts_like_a_bang(tmp_path):
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "feat(api): first")
    _git(tmp_path, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
    _git(
        tmp_path,
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        "refactor(data): rename the summary tables",
        "-m",
        "BREAKING CHANGE: queries naming summary_* must change",
    )
    out = _run(tmp_path)
    assert out.splitlines() == [
        "1 change(s) since v1.0.0 are not in a release yet:",
        "  - refactor(data): rename the summary tables",
    ]


def test_silent_when_a_release_covers_everything(tmp_path):
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "feat(api): first")
    _commit(tmp_path, "chore(release): v1.1.0 (#31)")
    _git(tmp_path, "tag", "-a", "v1.1.0", "-m", "v1.1.0")
    _commit(tmp_path, "build(deps): bump setup-uv (#28)")
    assert _run(tmp_path) == ""


def test_without_any_tag_it_says_how_to_start(tmp_path):
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "feat(api): first")
    assert "no vX.Y.Z tag yet" in _run(tmp_path)


def test_a_type_word_later_in_the_subject_or_the_phrase_in_prose_is_not_a_change(tmp_path):
    """louisville-open-data-cqg: the subject pattern matched anywhere after
    the sha, and --grep matched BREAKING CHANGE anywhere in the message, so
    commits git-cliff ignores were listed (and a follow-up release.sh then
    found nothing to bump)."""
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "feat(api): first")
    _git(tmp_path, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
    _commit(tmp_path, "chore: tidy the fix: helper notes")
    _commit(tmp_path, "test(ci): cover the perf: path")
    _git(
        tmp_path,
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        "docs: explain releases",
        "-m",
        "A BREAKING CHANGE footer bumps the major version.",
    )
    assert _run(tmp_path) == ""


def test_the_hyphenated_breaking_change_footer_counts(tmp_path):
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "feat(api): first")
    _git(tmp_path, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
    _git(
        tmp_path,
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        "refactor(data): rename the summary tables",
        "-m",
        "BREAKING-CHANGE: queries naming summary_* must change",
    )
    assert "  - refactor(data): rename the summary tables" in _run(tmp_path)
