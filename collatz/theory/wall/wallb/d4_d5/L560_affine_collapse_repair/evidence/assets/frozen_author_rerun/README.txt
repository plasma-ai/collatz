Frozen author-rerun inputs for L560

Source revision: 1daf126307b33f8a11b2d1582d6b5690043c82c0
Source tree: cad471d0099c025f27d1632433525261c6348b3a
Reader: collatz/theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/run_all.sh

Run the reader from a clone of the current corpus, with its ordinary Python
dependencies installed. The historical Git object is not required.

Read closure: the pinned L560 evidence/main.py and all 18 Python files
eagerly imported by tools/__init__.py. The program imports the frozen tools
closure with the existing PYTHONPATH setting. The environment must provide
plasma-wiki and typer, as required by the original package (plasma-wiki
>=1,<2; typer >=0.24,<1; Python >=3.11,<3.15).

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
