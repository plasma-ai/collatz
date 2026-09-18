---
name: theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted
desc: |
  The five planted controls of the L48 review (report attack 12), each a
  one-line edit of the frozen evidence/main.py at c031baa02 filed as a
  unified diff with the reviewer's --quick transcript: identity in place of
  the negation involution, dip comparison flipped, cycle seed 3 in place of
  5, no sign flip of b in the conjugation leg, sign error in the b = -1 rho
  recursion; each fails exactly the leg the report names and exits 1.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/_index|..]]

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m1_identity.out|m1_identity.out]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m1_identity.patch|m1_identity.patch]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m2_flipped_dip.out|m2_flipped_dip.out]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m2_flipped_dip.patch|m2_flipped_dip.patch]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m3_seed3.out|m3_seed3.out]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m3_seed3.patch|m3_seed3.patch]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m4_noflip.out|m4_noflip.out]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m4_noflip.patch|m4_noflip.patch]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m5_rho_sign.out|m5_rho_sign.out]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m5_rho_sign.patch|m5_rho_sign.patch]]: ...

***

The five planted controls are the reviewer's (report attack 12; grade
section 3): one-line edits of the author evidence `evidence/main.py` as
frozen at `c031baa02`, each run in `--quick` mode with the repository root
on `PYTHONPATH`. Each `.patch` is the unified diff of the reviewer's copy
against the frozen file, so that the control is reconstructed rather than
stored as a second copy of the harness; each `.out` is the reviewer's
transcript of that run. The frozen `evidence/main.py` is unchanged at this
filing (`git diff c031baa02 -- <path>` empty), so a patch applies to the
current file as well. To reconstruct and run one control, from a scratch
directory with the repository root as `$ROOT`:

```sh
git -C "$ROOT" show c031baa02:collatz/theory/models_computation/L48_b_blindness_theorem/evidence/main.py > main.py
patch main.py < "$ROOT"/collatz/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review_c031baa02/planted/m1_identity.patch
PYTHONPATH="$ROOT" python3 main.py --quick
```

Expected: exit 1, with the `FAILURES (... of 18 checks)` line of the
matching transcript. The edit and the leg each control makes fail:

- `m1_identity`: the negation involution replaced by the identity map;
  leg B fails (2 of 18 checks, both set identities).
- `m2_flipped_dip`: the dip comparison `mpow <= 2^j` flipped to `>`; leg C
  fails (2 of 18, the mod-4 split and the k = 1 boundary).
- `m3_seed3`: the cycle seed 3 in place of 5; leg D fails (2 of 18, the
  cycle and its never-dip inequality).
- `m4_noflip`: the sign of b not flipped in the conjugation leg; leg A fails
  (4 of 18, every rig's identity).
- `m5_rho_sign`: the b = -1 rho recursion given the b = +1 sign; leg E
  fails (2 of 18, both multipliers).

The mutation legs F1 and F2 of the harness pass under every control, as the
transcripts show. At this filing each control was reconstructed by the line
above from the frozen file, compared byte for byte with the reviewer's copy,
and run once with the repository's Python 3.12; each exited 1 and printed
its transcript's lines.
