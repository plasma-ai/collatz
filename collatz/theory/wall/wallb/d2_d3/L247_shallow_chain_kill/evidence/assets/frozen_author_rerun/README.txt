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
