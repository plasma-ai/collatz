---
name: theory/g1_tower/L13544_uniform_ramp_suffix_floor/evidence
desc: |
  Exact checks for the floor on a suffix of any binary ramp: the
  identity of a segment on real followers, integer and rational; the
  valuation of the Hankel determinants of the deposits; the rank
  statements and the integer of the proof on small segments; the
  final inequality and the size of n; and the lattice step on one
  small word. The claim itself begins at s = 1600 and no run reaches
  it.
tags: []
sources: []
created: 2026-12-02T22:45:00Z
updated: 2026-12-02T22:45:00Z
---

# theory/g1_tower/L13544_uniform_ramp_suffix_floor/evidence

[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/_index|..]]

[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13544_uniform_ramp_suffix_floor/evidence/main.py

Exit status 0 means every check passed. Everything is exact, in
integers and rational numbers. The run takes about a second;
`--quick` runs the same checks.

**What the run checks.** Section numbers are those of the
[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/_proof|proof page]].
The segments are the 24 with
$(s,n)\in\{(2,1),(3,1),(5,1),(4,2),(7,2),(6,3)\}$ and four tapes.

1. **The followers.** For each segment, the least positive integer
   that writes it, and the rationals with numerator 1 and $-1$ that
   write it, replayed letter by letter.
2. **The identity (1.1)** at the two ends of each of these 72
   followers, and **(1.2)**: $bF(X_0)+B(p+b)$ has valuation at least
   $8sn$.
3. **The numerator alone does not pay** (section 7): the followers
   with numerator $\pm1$ have denominators within 8 bits of the number
   of letters of the segment.
4. **Lemma 2.1** on 120 determinants of sizes 1 to 6 with tapes drawn
   by a fixed seed: the valuation is $n(2n^2+4n-1+B_n)$.
5. **Lemma 2.2 and section 3** on the segments with $n\le2$: no
   nonzero row of degree below $n$; the rows of degree at most $n$
   form a plane whose values at $X_0$ are independent.
6. **Section 4** on the same segments at the least positive integer:
   a basis row has a nonzero form, and $3^{4sn}$ times it is an
   integer divisible by $2^{8sn}$.
7. **Section 5:** the final inequality for $2\le n\le400$ and
   $s\ge400n^2$, with $3^5<2^8$, $2n\le2^{n^2}$ and $n+1\le2^n$; and
   the size of $n=\lfloor\sqrt s/20\rfloor$ on a sample of $s$ from
   1600 to $10^8$.
8. **Section 6**, the mechanics only, on one word at $s=3$: a reduced
   basis of the lattice has determinant $2^E$ and one of its vectors
   has exact order $E$.

**What the run does not check.** The claim begins at $s=1600$, where
a segment has about 25600 letters and the bound is 3200 bits; the run
checks the identities and inequalities of the proof at small sizes,
where the claim asserts nothing.
