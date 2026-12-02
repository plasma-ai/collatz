---
name: theory/g1_tower/L13539_alternating_ramp_exclusion/evidence
desc: |
  Exact checks for the exclusion of the alternating ramp: the phase
  identity, the series and its agreement with L3444's, the valuation,
  integrality and margin of the mixed-grid determinant for sizes up to
  6, the explicit bounds for sizes up to 300, two finite prefixes, the
  same formulas at five slopes and offsets, and the least assignments
  at slope 1, with the sizes at which the formula fails there.
tags: []
sources: []
created: 2026-12-02T10:31:27Z
updated: 2026-12-02T10:54:37Z
---

# theory/g1_tower/L13539_alternating_ramp_exclusion/evidence

[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|..]]

[[theory/g1_tower/L13539_alternating_ramp_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13539_alternating_ramp_exclusion/evidence/main.py

Exit status 0 means every check passed. Everything is exact: rational
arithmetic for the determinants, residues modulo a power of 2 for the
2-adic values, integer comparisons of the form
$2^A3^B\ge\|P_n\|_1^m$ for the margins, and ball arithmetic at 200
bits for the three constants. The determinant is found by evaluation
at $n+1$ integers and interpolation. With `--quick` the sizes stop at
4 and the size 11 of check 7 is skipped.

**What the run checks.**

1. **The phase identity** $p_{s+r}-p_s-p_r=4sr-\eta_s\eta_r$ and the
   closed form of $p_j$, for the tape and for the ramp $4j+5$.
2. **The series.** Modulo $2^{1000}$: the integer $32\rho-1$ follows
   the word through its first 20 runs, 890 steps; and $F(h)=9f$ at
   $h=256/6561$.
3. **The determinant**, for $n\le6$, on the tape and on the ramp
   $4j+5$: $v_2(Z_n(3/2,f))=R_n+H_n$, with the values
   $11,50,137,282,509,824$ on the tape; $P_n$ has integer
   coefficients; $v_2(P_n(f))=V_n$; and
   $V_n-\log_2\|P_n\|_1\ge\delta n^3-10n^2$.
4. **The explicit bounds** of sections 4 and 5 of the proof, for
   $n\le300$, with the closed form of $R_n$.
5. **The constants**: $3^5<2^8$, $\delta=0.4777\ldots>2/5$,
   $\delta/16=0.0298\ldots$, and $\delta n^2-10n>n^2/5$ at $n=64$.
6. **Two finite prefixes.** The least positive integers with the first
   8 and the first 16 runs have 164 and 579 bits. For each, with
   $n=k/4$, the integer $P_n(-243M)$ has valuation exactly $V_n$ and
   $2^{V_n}\le(243M)^n\|P_n\|_1$.
7. **Every slope**, section 7 of the proof. For run lengths
   $cj+d+(j\bmod2)$ with $(c,d)=(1,4),(1,1),(2,4),(3,2),(4,5)$: the
   valuation (15), the integrality of $P_n$ with the power (16) and the
   margin (17), at $n\le6$ ($n=2,4,6$ when $c=1$); and the bounds of
   that section for $n\le200$. At slope 1, among all sizes
   $n=2,\ldots,9$ and $n=11$, the formula for the valuation fails
   exactly at $n=5$ and $n=11$.
8. **The least assignments at slope 1**, for $n\le7$, by listing every
   assignment of the row factor. For even $n$ the reverse assignment
   is the only least one, by a margin of 2. For odd $n$ the least ones
   are the reverse assignment with any set of disjoint adjacent swaps,
   and their signed number is $1,-1,0,1$ at $n=1,3,5,7$.

**What the run cannot show.** The claim is for every $n$ and every
$k$. The run tests the formulas of the proof at small sizes and its
bounds on a range; it does not replace the proof.
