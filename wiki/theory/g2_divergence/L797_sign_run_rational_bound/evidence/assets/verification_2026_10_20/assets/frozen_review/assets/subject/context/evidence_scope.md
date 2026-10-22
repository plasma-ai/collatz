[cut]

Run `uv run --no-sync python
wiki/theory/g2_divergence/L797_sign_run_rational_bound/evidence/main.py`
from the repository root (`--quick` for a reduced sample). Both modes take a
few seconds. The checks test the implication on rational instances; the
universal statement is the proof.

[cut]

Run `uv run --no-sync python
wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/evidence/main.py`
from the repository root (`--quick` for a shorter prefix). Both modes take a
few seconds. The checks corroborate the proofs on the lead page at their
stated finite range.

[cut]

Run `main.py` from the repository root with the repository's Python
environment. The default checks prefixes of length 9000 for three choice
streams, all eight choices through the first three eligible flips on
prefixes of length 10000, and every completed selected window. `--quick`
uses shorter prefixes. Every verdict uses exact integer arithmetic;
finite placement scans only corroborate the proof.

[cut]
