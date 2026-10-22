---
name: theory/g2_divergence/L799_minor_content_height_separation/evidence
desc: |
  Deterministic exact arithmetic for the literal r=12288 signed window:
  actual jump, two modular ranks, every signed agreement, normalized
  cofactors, integral congruence lifts and both height comparisons.
tags: []
sources: []
created: 2026-10-20T20:15:55Z
updated: 2026-10-20T20:15:55Z
---

# theory/g2_divergence/L799_minor_content_height_separation/evidence

[[theory/g2_divergence/L799_minor_content_height_separation/_index|..]]

[[theory/g2_divergence/L799_minor_content_height_separation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L799_minor_content_height_separation/evidence/main.py
```

The full run uses Python integers and the repository's pinned
`python-flint`, with one FLINT thread. It reconstructs the large
integer data afresh and uses bounded polynomial blocks for the
integer convolution. Its expected runtime is about half an hour,
below 2 GiB. It reads no network, private input, cached verdict
or external source, and writes no result files.

The exact input is [assets/signs.txt](assets/signs.txt), a word of
36865 literal signs indexed from zero. It was obtained from
Python's `Random(20261020371)` sign stream and retained after
the exact qualification test. The stream and a search outcome
are not premises: the checker consumes only the literal word.
No file digest is used as an acceptance condition.

The default run checks these distinct obligations:

1. Dense small integer determinants, finite-field ranks, direct
   signed-run enumeration, corrupted covectors, block-convolution
   boundaries and a quotient map with nontrivial finite kernel test the
   implementations and their failure cases.
2. Polynomial module-basis identities certify three nonsingular
   Hankel matrices over F_5. The proof extracts recurrence
   consistency and minimality ranks, the actual difference
   jump, and both required window ranks.
3. A bitset scan covers every lag, both signs and every
   interval length in [1,3r]. An exact rational enclosure
   certifies the strict collision bound.
4. Modular cofactor calculations and Chinese remainders,
   with a rigorous Hadamard reconstruction bound, recover
   all normalized cofactors. A bounded-memory integer
   convolution checks the covector equations and every
   free-column image.
5. A unit image certifies the common-minor lower bound.
   Every proposed pair basis is checked for its two
   congruences and determinant. L784 supplies the
   integral kernel identities and full-span conclusion
   from these exact data.
6. Exact integer inequalities test D/g>2^(5r) and
   height at most 2^((9/2)r) for the entire constructed
   spanning family.

The optional `--quick` runs the small controls and all of
the literal input's qualification checks, but omits the
large integer reconstruction and all height conclusions.
Its success message expressly records that reduced scope.
Every failed mathematical obligation returns a nonzero
exit, including under `python -O`.

The [proof](../_proof.md) states the mathematical bridges
from the checked identities. In particular no numerical
conditioning or lattice-covolume estimate is used as
an integral lifting theorem. The program does not store
or individually multiply 24576 long lifted vectors:
the checked congruences and the elementary L784 proof
certify all of them. This is author evidence for a
finite statement, not independent review or an
unbounded-level reduction.

**Author verification record.** The subject is
`wiki/theory/g2_divergence/L799_minor_content_height_separation/`.
On 2026-10-20 UTC its full `evidence/main.py` entry point,
`evidence/util/arithmetic.py` helper and retained
`evidence/assets/signs.txt` were checked under
`python -O`, with one thread and a 2 GiB process-tree ceiling.
The run exited zero with `ALL CHECKS PASS (7 checks)`.
It reproduced the actual-jump, rank, complete-scan, content
and height values stated on the claim page. The exact
convolution and all pair checks took about 57 seconds
after the cofactor reconstruction. The mathematical
bridges remain the author-recorded proofs of L799
and L784; this execution is not independent review.
