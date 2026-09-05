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
manifest lists every original repository-relative path, Git mode and blob ID,
byte length and SHA-256, together with the source commit and root tree. Archive
members preserve the original bytes and paths; ownership and timestamps are
normalized as specified in manifest.json. The shell reader verifies the fixed
source revision and archive SHA-256 before extraction into disposable scratch.

The source programs and mathematical checks are unchanged. This asset does not
update the reviewed statement or establish a new verdict or verification tier.
Historical claim/proof pages and other context read by the report are outside
this runtime-input snapshot; their separate custody is not discharged here.
No successful run output, run logs, node archives, tests, or unrelated research
pages are included. Python and third-party packages remain environment
dependencies rather than frozen inputs.
