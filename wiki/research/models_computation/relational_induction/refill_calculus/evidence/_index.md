---
name: research/models_computation/relational_induction/refill_calculus/evidence
desc: "Exact word witnesses, finite depth certificate, separate decoder oracles and declared residual screens for L8237\u2013L8241."
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T22:06:56Z
---

# research/models_computation/relational_induction/refill_calculus/evidence

[[research/models_computation/relational_induction/refill_calculus/_index|..]]

[[research/models_computation/relational_induction/refill_calculus/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/refill_calculus/evidence/main.py
```

The default is the full check, expected to take several minutes on one CPU.
The same command with `python -O` retains every obligation. `--quick`
omits the 100000-source phase certificate and the larger diagnostic screens,
so it does not certify L8239. Only Python integers and `Fraction` values
decide the inequalities; the phase logarithm is only an initial estimate
adjusted by exact integer-power comparisons.

The mathematical owner is
[[research/models_computation/relational_induction/refill_calculus/_index|the refill calculus]].
All checks are author checks. Separate algorithms in this package do not
constitute independent fresh-context review or raise any claim's tier.

- `assets/seed_words.json` retains the three full native word witnesses
  and the signed 2490369-to 17 path used by L8237. The checker reconstructs
  them and verifies their exact counts, carries and native replays at
  r=5,15,20,100 and S=2,8,12. These finite replays calibrate the
  universal prose proofs.
- `util/common.py`, `dyadic.py` and `crossing.py` implement L8238's
  exact residue-and-carry decoders. A separate free-word oracle checks
  every post-exit root through length 10 at anchors 1,5,7,10,17.
  The dyadic oracle checks255 roots and 12,514 inverse states through
  length 8. The crossing oracle checks26,642 small words over four roots
  and ternary depths1,2,3.
- `util/phase.py` reconstructs L8239's267-node denominator tree,
  73 integer leaves, corrected potential, and every native signed
  trajectory from 2 through 100000 used for the depth certificate. It
  rejects an unresolved trajectory or unexpected terminal cycle, verifies
  both finite depth sets, and checks the exact carry margin. These finite
  inequalities are essential inputs to the prose reduction for all r>=15
  and unbounded even work; cached output cannot replace this check.
- `util/compound_checks.py` checks the compound affine constants, native
  valuation guards and exact threshold of L8240, and all eighteen CRT
  instances used for L8241's two-run exclusions. The complete two-run
  procedure is also compared with a separate forward-orbit oracle on
  3,748 pairs. The displayed counterinstance's6,855 middle-run cases
  are recomputed. Neither oracle assumes Collatz convergence.
- `util/crossing_checks.py` checks both full L8236 transports and the
  entire specified dyadic corridor for q=1,2,3,5,10. The symbolic
  coefficient and anchor inequalities, not a single large integer,
  extend these corridor decisions to all r>=15 and positive guarded w.
- `util/screens.py` checks the complete361-pair short-refill screen,
  the stated constant-chain images, the deterministic2048-word diagnostic,
  the full1,427,280-candidate band/depth screen and the fixed-shift
  test. Their finite domains are limitations, not completeness premises.

- `util/diagnostics.py` checks every first-defect guard for q=1,2,5,
  the declared immediate cycle and bounded transient-anchor failures, the
  four-letter local-donor tests and the homogeneous-carry tests. Their
  finite domains are stated on the mathematical owner.

Generated details go only to ignored `output/`. The default run reads no
cached success output, no external paper, no private path and no hash-pinned
input. General coverage, unknown positive-anchor bounds, arbitrary crossing
depth and a global decreasing trace are outside its verdict.
