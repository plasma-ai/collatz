---
name: theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence
desc: |
  Exact integer, Fraction, and 60-digit mpmath.iv verification suite for
  L13730 checking q = 3..8 locked-Ford Bareiss counts and every-cut both-sign
  floors, q = 9 256-trail enumeration and Bareiss cofactor (> 2^195), exact
  2nd-order Bonferroni 43-bit bound (< 2^(-204)), modular-carry additivity
  and q = 6 / q = 8 encoder controls, cyclotomic Phi_k(S) divisibility
  (k = 2, 4, 8), a - alpha d / 2 > 3 for d = 8..50, exhaustive deg 2..7
  feedback-polynomial exclusion, plus optional full C/ctypes replays of all
  depth-15 screens (--replay-d15-1350, --replay-d15-1536).
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_index|..]]

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence/main.py|main.py]]: Exact integer, interval, and optional C/`ctypes` replay verification driver for `L13730`.

***

The verification driver [main.py](main.py) runs exact integer and 60-digit
`mpmath.iv` checks (and provides optional full C/`ctypes` replay flags for
the depth-15 bulk screens) to verify:

1. **Clause (a):**
   - Exact locked-Ford outgoing-Laplacian Bareiss completion counts AND live
     every-cut both-sign height floors for $q = 3..8$ (`2, 4, 40, 1088, 25141248, 5399141952589398016`
     with floors `27, 55, 106, 205, 387, 772 > 3 M` and $D^{100} \ge 2^M$;
     $q = 3..7$ in `--quick`), plus live enumeration of all 256 disjoint
     96-bit trails from Ford(9) rotation 426 and exact Bareiss cofactor
     `202,289,411,394,297,329,303,301,807,583,840,812,237,673,564,128,235,487,232`
     ($256 D > 2^{195}$).
   - Live exact 2nd-order Bonferroni binary Gaussian elimination computing
     `5,295,144,788,736 < 2^(-204) * 2^247` for 43-bit de Bruijn prefixes,
     exact algebraic $r = 15$ distinct linear-recurrence prefix count
     `1,431,655,766`, signed $+u/-u$ and $\mathbb{Z}[1/5]$ rational controls,
     and the 73-bit de Bruijn-extendible witness (`1534`-bit head).
2. **Clause (b):** Exact modular-carry additivity (vanishing mixed second
   difference and lowest $2$-adic valuation separation $E(g_{< j}) + a$),
   end-to-end deterministic $q = 6$ Arithmetic Selection Lemma replay, and
   live $q = 8$ PCR minimum-$k$-substring fixed-Cartesian-product additivity.
3. **Clause (c):** Explicit cyclotomic $\Phi_k(S) = S^{k/2} + 1$
   divisibility verification on $k = 2, 4, 8$ (plus the $k = 2$ identical-row
   `01, 01` half-turn-period counterexample), 60-digit verification of
   $a - \alpha d / 2 > 3$ for $d = 8..50$, exhaustive verification of all
   invertible degree-$q$ polynomials over $\mathbb{F}_2[x]$ ($q = 2..7$;
   $2..6$ with `--quick`), and the degree-$12 = 5 + 7$ primitive-product
   example with period $31 \cdot 127 = 3937 > 2^{11}$.

## Default run vs. full depth-15 C replays

To keep default verification under 5 seconds, [main.py](main.py) runs all
small-order Bareiss counts and every-cut floors ($q = 3..8$), the $q = 9$
256-trail enumeration and cofactor, the exact 2nd-order Bonferroni binary
elimination, both encoder controls, and all Clause (c) checks live. Pass
`--replay-d15-1350` ($\approx 60\text{s}$) to replay the Clause (a1)
four-block streaming join (`4,294,967,296 x 4,402,561,509 -> 59,010,808 -> 0`)
and `--replay-d15-1536` ($\approx 109\text{s}$) to replay the Clauses
(a2)–(a5) 43-bit uniqueness, 36-bit full-height slice, 256-trail outside/inside
screens, and all four 49-bit structured screens from scratch via C/`ctypes`.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence/main.py
```
