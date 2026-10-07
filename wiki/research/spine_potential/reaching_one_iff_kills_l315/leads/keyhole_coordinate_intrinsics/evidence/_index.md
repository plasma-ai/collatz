---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics/evidence
desc: |
  Exact stdlib certificates for the intrinsics lead: the (A,0) single-rung
  optimum exhaustively with its closed form, the O(1) two-rung fiber formula
  against brute force including unrealized readings, soundness and exact
  completeness of the intrinsic (a)+(b) test, the adjacent-collision count
  2^A - D at every rung in range with 1 < D < 2^A, and the tight and lossy
  Q = floor(2^A/D) checks, with a planted-mutation audit that must fail
  closed.
tags: []
sources: []
created: 2026-07-31T07:55:46Z
updated: 2026-10-07T22:37:43Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics/evidence/main.py|main.py]]: ...

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics/evidence/mutation_audit.py|mutation_audit.py]]: ...

***

`main.py` is stdlib-only, exact integers, and exits nonzero if any check
fails. Its eleven exit-determining rows:

1. **(A,0) sole fiber and closed form** — exhaustive over all \(2^A\)
   residues at \(A=2\ldots18\): the sole doubleton is \(\{0,1\}\), no
   oversized fiber, and the closed form (\(0\) on \(\{0,1\}\), \(2^A-R\)
   otherwise) is exact at every residue.
2. **(A,0) raw window constraints** (\(1<D<2^A\), \(D\) odd) at
   \(A=2\ldots39\).
3. **(A,0) not admissible of record** — the rung definition carries
   \(K\ge1\), so no \((A,0)\) with \(A=2\ldots39\) is admissible, while
   \((19,12)\) and \((8,5)\) still pass.
4. **(A,0) tightness** (\(Q=1\)) on the same range.
5. **O(1) fiber formula** — agrees with brute force over **all**
   \((\rho_4,\rho_A)\) pairs at \(A=5,6,7,8,9,12\), including the
   unrealized readings where it must return the empty set.
6. **Soundness** — every real seed's coordinate passes the intrinsic
   (a)+(b) test, including the junction cases \(2^{11}+1\) and
   \(2^{16}+1\) where the membership (not congruence) form of (b) is
   exercised.
7. **Completeness** — at heights \(\{5,7,9\}\), exactly \(511=2^9-1\)
   coordinate tuples pass (a)+(b) and every one is realized by a seed: the
   test exactly characterizes the image there.
8. **Non-vacuity** — 3748 of 3875 raw triples are rejected by the test.
9. **Adjacent-collision count** — the number of \(z\) with
   \(r(z+1)=r(z)\) equals \(2^A-D\) exhaustively at every \((A,K)\) with
   \(1<D<2^A\), \(A=3\ldots14\), \(K=0\ldots11\), the \(K=0\) rungs outside
   the admissible class included.
10. **Tight rungs** — \(Q=1\) at \((A,1)\) for \(A=5\ldots29\).
11. **Spine lossiness** — \(Q=\lfloor2^A/D\rfloor\ge6\) at each of the
    eight pinned transport-spine rungs; the row prints the values
    \(Q\in\{6,19,73,26,40,87,478,107\}\) but checks only \(Q\ge6\), and
    does not compare \(Q+1\) with the lift-count bounds of the
    [[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/_index|L690 derivation]].

`mutation_audit.py` plants six content mutations — the (A,0) closed form
and its expected doubleton, the \(\rho_A<3\) lift branch, the junction
membership, and the spine and tight \(Q\) checks — and requires every mutated
run to exit nonzero with a named failure.

Exact rerun:

```sh
python3 evidence/main.py
python3 evidence/mutation_audit.py
```
