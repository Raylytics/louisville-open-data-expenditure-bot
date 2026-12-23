"""infra/preview.sh `ok` against stubbed docker/curl (roborev 6026): the
health snapshot deploy.sh decides on must come from a container built from
HEAD, never from one left running at an earlier commit."""

import json
import os
import subprocess
from pathlib import Path

import pytest
from test_deploy_script import _clean_tree, data_fingerprint

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "infra" / "preview.sh"
HEALTH = {"status": "ok", "tables": {"expenditures": 7}, "cache_version": "cafe0001"}


def _head():
    return subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()


@pytest.fixture
def ok(tmp_path):
    if not _clean_tree():
        pytest.skip("working tree is dirty; `ok` (correctly) refuses first")
    files = [REPO / ".preview-ok", REPO / ".preview-health.json"]
    saved = {p: (p.read_text() if p.exists() else None) for p in files}
    for p in files:
        p.unlink(missing_ok=True)
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    # docker inspect answers the container's labels: lou.data, else lou.sha
    (bin_ / "docker").write_text(
        '#!/bin/sh\ncase "$*" in *lou.data*) printf "%s" "$DATA_LABEL" ;; *) printf "%s" "$LABEL" ;; esac\n'
    )
    data = tmp_path / "data"
    data.mkdir()
    (data / "lou.duckdb").write_bytes(b"x")
    (data / "rag_documents.duckdb").write_bytes(b"x")
    (bin_ / "curl").write_text(f"#!/bin/sh\nprintf '%s' '{json.dumps(HEALTH)}'\n")
    for f in bin_.iterdir():
        f.chmod(0o755)

    def run(label, data_label=None):
        env = dict(
            os.environ,
            PATH=f"{bin_}:{os.environ['PATH']}",
            LABEL=label,
            DATA_LABEL=data_fingerprint() if data_label is None else data_label,
            LOU_DATA_DIR=str(data),
        )
        return subprocess.run(["/bin/bash", str(SCRIPT), "ok"], env=env, capture_output=True, text=True, timeout=30)

    yield run, files
    for p, before in saved.items():
        if before is None:
            p.unlink(missing_ok=True)
        else:
            p.write_text(before)


def test_ok_records_the_snapshot_of_a_preview_built_from_head(ok):
    run, (mark, snap) = ok
    proc = run(_head())
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert mark.read_text().strip() == _head()
    assert json.loads(snap.read_text()) == {
        "sha": _head(),
        "tables": HEALTH["tables"],
        "cache_version": "cafe0001",
        "data": data_fingerprint(),
    }


@pytest.mark.parametrize("label", ["0" * 40, "", "HEAD-dirty"])
def test_ok_refuses_a_preview_built_from_another_tree(ok, label):
    run, (mark, snap) = ok
    proc = run(_head() + "-dirty" if label == "HEAD-dirty" else label)
    assert proc.returncode == 1 and "not HEAD" in proc.stdout
    assert not mark.exists() and not snap.exists()


@pytest.mark.parametrize("data_label", ["", "0" * 64])
def test_ok_refuses_when_the_data_changed_since_the_build(ok, data_label):
    """louisville-open-data-3k9: the snapshot must describe the data the
    preview image was built from, which deploy.sh then checks again."""
    run, (mark, snap) = ok
    proc = run(_head(), data_label=data_label)
    assert proc.returncode == 1 and "changed since the preview was built" in proc.stdout
    assert not mark.exists() and not snap.exists()
