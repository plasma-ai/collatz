Frozen author-rerun inputs for L198

Source revision: 9c3fef71fe7d43a7af769ad3548a15c6e2575d9d
Source tree: 420d5c481274338010b62667f1b7a4b2a92cfee2
Reader: collatz/theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/run_all.sh

Run the reader from a clone of the current corpus, with its ordinary Python
dependencies installed. The historical Git object is not required.

Read closure: the pinned L198 evidence/main.py and all 18 Python files
eagerly imported by tools/__init__.py. The original tools/pyproject.toml and
tools/README.md are also required by the retained pip-install step. That
step still installs the original package in an isolated virtual environment;
pip needs access to its declared dependencies and build backend, either
through an available package cache/index or an offline wheelhouse. No
third-party dependency versions have been substituted or newly pinned.

The archive contains only inputs needed by this retained shell rerun. Its
`tools/` members are the repository's own shared tools package as it was laid
out at the source commit (package sources under `tools/tools/`), kept so the
pinned program imports the code it ran with; they are not a separately
authored package. The manifest lists every original repository-relative path,
Git mode and blob ID, together with the source commit and root tree. Archive
members preserve the original bytes and paths; ownership and timestamps are
normalized as specified in manifest.json. The shell reader checks the
manifest's source commit against its fixed pin before extraction into
disposable scratch.

The source programs and mathematical checks are unchanged. This asset does not
update the reviewed statement or establish a new verdict or verification tier.
The source revision is not in the repository's history. The claim folder's own
pages at that revision (card, proof, evidence index and program) are preserved
as plain files in ../frozen_subject/; pin-context pages outside the folder that
the report also read are not part of this snapshot.
No successful run output, run logs, private runtime archives, tests, or
unrelated research pages are included. Python and third-party packages remain
environment dependencies rather than frozen inputs.
