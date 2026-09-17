Frozen author-rerun inputs for L247

Source revision: 9c3fef71fe7d43a7af769ad3548a15c6e2575d9d
Source tree: 420d5c481274338010b62667f1b7a4b2a92cfee2
Reader: collatz/theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/verify/leg_a_author_rerun.sh

Run the reader from a clone of the current corpus, with its ordinary Python
dependencies installed. The historical Git object is not required.

Read closure: the pinned L247 and L246 evidence/main.py programs and all
18 Python files eagerly imported by tools/__init__.py. L246 supplies the
forward 200/2001/20011-bit exhibits checked by the existing leg. The programs
import the frozen tools closure with the existing PYTHONPATH setting. The
environment must provide plasma-wiki and typer, as required by the original
package (plasma-wiki >=1,<2; typer >=0.24,<1; Python >=3.11,<3.15).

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
pages at that revision (card, proof, doors, evidence index and program) are
preserved as plain files in ../frozen_subject_9c3fef71/; pin-context pages
outside the folder that the report also read are not part of this snapshot.
No successful run output, run logs, private runtime archives, tests, or
unrelated research pages are included. Python and third-party packages remain
environment dependencies rather than frozen inputs.
