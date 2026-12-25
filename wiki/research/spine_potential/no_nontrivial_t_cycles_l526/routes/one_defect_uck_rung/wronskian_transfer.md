---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer
desc: |
  Wronskian transfer for one-defect words: identities, nonvanishing,
  conductor strata, exact residue/CRT predicates, and canonical bounded
  coverage. The linked uniform closure excludes W-divisibility at
  m >= 92; Hercher excludes actual cycle hits at smaller m. Tier 0.
tags: []
sources: []
created: 2026-09-07T11:00:00Z
updated: 2026-12-24T11:34:59Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/wronskian_transfer

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/_index|..]]

***

This page is the editable proof sketch of the one-defect rung. Every result
below is author-recorded (tier 0); the exact checks live in
`evidence/wronskian_transfer/main.py` and are named where they apply.
Tiers of cited claims are read live from `wiki/lemmas.md`.

The [uniform closure](uniform_closure.md) completes the target using these
identities, L328 width control, the exact initial 2-adic depth, and Hercher's
published small-m exclusion. The proof is author-recorded and independent
scrutiny remains outstanding.

## Target

For integers `m >= 2`, `k, h, k', h' >= 1` with `(k', h') != (k, h)`, and
`1 <= b0 <= m`, let `C = (k, h)` be the circuit word `(1^{k-1}, h+1)`,
`C' = (k', h')`, and

    w_{b0} = C^{b0-1} C' C^{m-b0},   K = (m-1)k + k',   A = (m-1)(k+h) + k' + h',
    Delta = 2^A - 3^K,   rho(w) = SUM_{i<K} 3^{K-1-i} 2^{E_i}  (E_i the prefix sums).

**Target.** If `Delta > 0` then `rho(w_{b0}) / Delta` is not a positive integer,
for every `m`, every circuit pair, every `b0`, with `K` unbounded.

Since `rho > 0`, "positive integer" is divisibility. A positive integer
`x = rho(w)/Delta` is a genuine cycle by the full elementary bridge in
[the closure page](uniform_closure.md): a negative 2-adic valuation cannot
return to an integer, and an even integer iterate would make the next one
nonintegral. Thus every iterate is odd with the specified exact exponent.
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2, tier 1, supplies
the shortcut-map cycle equation and its necessity/realizability caveat]];
the sufficiency bridge for these positive exponent words is proved here,
not inferred from a stronger reading of L2's statement.

## Notation

For a word `u`: `|u|` its length, `A(u)` its letter sum,
`D(u) = 2^{A(u)} - 3^{|u|}`, `rho(u)` as above. For circuits,
`D(C) = 2^{k+h} - 3^k` (never zero), `r_C = rho(C) = 3^k - 2^k`, likewise
`D(C')`, `r_{C'}`. Put `Q = 2^{k+h}/3^k`, `Q' = 2^{k'+h'}/3^{k'}`; then
`Delta = 3^K (Q^{m-1} Q' - 1)`, so `Delta > 0` iff `Q^{m-1} Q' > 1`. The
sign of `D(C)` is the sign of `Q - 1`. The **Wronskian** of the pair is

    W = W(C, C') := r_{C'} D(C) - r_C D(C')
      = 3^{k'} 2^k (2^h - 1) - 3^k 2^{k'} (2^{h'} - 1) + 2^{k+k'} (2^{h'} - 2^h).

## Lemmas

**Lemma 1 (concatenation).** `rho(uv) = 3^{|v|} rho(u) + 2^{A(u)} rho(v)`.
Split the defining sum at index `|u|`; the prefix sums of `v` inside `uv`
are `A(u) + E_j(v)`.

**Lemma 2 (rotation).** `2^{A(v)} rho(uv) == 3^{|v|} rho(vu)  (mod D(uv))`.
By Lemma 1 twice, `2^{A(v)} rho(uv) = 3^{|v|} 2^{A(v)} rho(u) + 2^{A(uv)} rho(v)`
and `3^{|v|} rho(vu) = 3^{|v|} 2^{A(v)} rho(u) + 3^{|uv|} rho(v)`; the
difference is `(2^{A(uv)} - 3^{|uv|}) rho(v)`. Since `gcd(6, Delta) = 1`,
`Delta | rho` has one truth value on a cyclic word. Every statement below is
issued at the rotation `C' C^{m-1}` (`b0 = 1`) and transports to every `b0`.
This replaces the route's earlier exhaustive `K <= 12` check with a proof
(the check stays as a control in `evidence/main.py`).

**Lemma 3 (Wronskian transfer, general form).** For any words `u, v`,

    D(u) rho(vu) = rho(u) D(vu) + 3^{|u|} W(u, v),   W(u, v) := rho(v) D(u) - rho(u) D(v).

Expand the right side with `D(vu) = 2^{A(u)+A(v)} - 3^{|u|+|v|}`: the terms
`rho(u) 3^{|u|+|v|}` cancel, leaving
`D(u) [2^{A(v)} rho(u) + 3^{|u|} rho(v)] = D(u) rho(vu)` by Lemma 1. (The same
identity family as the transfer determinant of L618 on the convergent ladder,
cited as context only.) Checked on seeded word pairs (probe check 1).

**Lemma 4 (comb specialization).** `rho(C^j) = r_C Sigma_j` and
`D(C^j) = D(C) Sigma_j` with `Sigma_j = SUM_{i<j} 2^{(k+h)i} 3^{k(j-1-i)}`
an integer (Lemma 1 and the geometric sum). Taking `u = C^{m-1}`, `v = C'` in
Lemma 3 and dividing by `Sigma_{m-1}`:

    D(C) rho(C' C^{m-1}) = r_C Delta + 3^{(m-1)k} W.

Both sides equal `r_C 2^A + 3^{(m-1)k} r_{C'} D(C) - 3^{(m-1)k} r_C 2^{k'+h'}`,
which is the route's six-monomial display of record at `b0 = 1`. So the
display's "m enters only through the cell" means exactly: **W is free of m
and of b0**. Checked exhaustively on the bounded-K core at `K <= 16`
(111,093 tuples) and on 400 seeded samples outside it (probe check 2).

**Lemma 5 (nonvanishing and 2-adic valuation).** If `k != k'` then
`v_2(W) = min(k, k')`: in the displayed three-term form, one of the first
two terms has that valuation and the other two are strictly deeper. If
`k = k'` then `W = 2^k (2^h - 2^{h'})(3^k - 2^k)` and `v_2(W) = k + min(h, h')`.
Hence `W != 0` exactly when `C != C'`: the defect condition is the
nonvanishing condition. For the comb (`C = C'`) `W = 0` and Lemma 3 says
nothing, which is the correct form of the route's Steiner false-mint guard.
(Probe check 3.)

**Lemma 6 (m-free transfer).** If `Delta | rho(w_{b0})` for some `b0`, then
`Delta | W`; writing `W = j Delta`, `j` is a nonzero integer with
`v_2(j) = v_2(W)` and `0 < |Delta| <= |W| / 2^{v_2(W)}`. In a positive
cell this bounds Delta itself. Proof: Lemma 2 moves
the hypothesis to `b0 = 1`; Lemma 4 gives `Delta | 3^{(m-1)k} W`; and
`gcd(3, Delta) = 1`. Moreover, with `x` the cycle element at the start of
`C'` and `y = C'(x)` the element at the start of `C^{m-1}`,

    D(C) x = r_C + 3^{(m-1)k} j,     D(C) y = r_C + 2^{(m-1)(k+h)} j,

so `y - x = j Sigma_{m-1}`. The first is Lemma 4 divided by `Delta`; the
second follows from the conjugation `x - xi = Q^{-(m-1)} (y - xi)`, where
`xi = r_C / D(C)` is the fixed point of the affine map of `C`. The converse
of the first sentence is not claimed: `Delta | W` is necessary, not
sufficient, for `Delta | rho` (a common factor of `D(C)` and `Delta` could
break it). More precisely, for `Delta | W` and `j = W/Delta`,

    Delta | rho(C' C^{m-1})  iff  D(C) | r_C + 3^{(m-1)k} j.    (J)

This follows by dividing Lemma 4 by Delta. Thus the two tests together are
an exact integrality criterion. For `Delta > 0`, the resulting integer
quotient is positive because rho > 0. Theorem A, Theorem B, and the
large-m closure exclude `Delta | W`; the published small-m result excludes
actual cycle hits, using (J) or directly the hit-to-cycle bridge.

**Sign control.** The transfer is sign-blind. At the `(K, A) = (7, 11)` twin
cell (`C = (3, 3)`, `C' = (4, 1)`, `m = 2`, `Delta = -139`), the 17-cycle of
`3n - 1` is the element `x = -17` of `3n + 1`, and indeed
`W = 3336 = (-24)(-139)`, `v_2(W) = 3 = min(k, k')`,
`D(C) x = 37 (-17) = 19 + 27 (-24)`. Probe checks 6 and 7 verify this and
that at `Delta < 0` cells of the core (`K <= 12`) the only divisible
one-defect words are the two descriptions of this cyclic word.

## Theorem A: both conductors positive, every m

**Theorem A.** If `D(C) > 0` and `D(C') > 0` (so `Q, Q' > 1` and `Delta > 0`
automatically), then `Delta > |W|` for every `m >= 2`; hence `Delta` does
not divide `rho(w_{b0})` for any `m` and any `b0`.

Proof. Since `Q > 1` and `K >= k + k'`,

    Delta = 3^K [ Q^{m-1} (Q' - 1) + (Q^{m-1} - 1) ]
          >= 3^{k+k'} [ (Q' - 1) + (m - 1)(Q - 1) ]
          >= 3^{k+k'} [ (Q - 1) + (Q' - 1) ],

using `Q^{m-1} >= 1` on the first bracket and Bernoulli on the second.
On the other side, `r_C < 3^k` and `r_{C'} < 3^{k'}` give

    |W| <= r_{C'} D(C) + r_C D(C') < 3^{k'} D(C) + 3^k D(C') = 3^{k+k'} [ (Q - 1) + (Q' - 1) ].

So `Delta > |W| > 0` (Lemma 5), `Delta` does not divide `W`, and Lemma 6
finishes. The argument uses no Diophantine approximation and no bound on
`m`, `k`, `h`, `k'`, `h'`. Probe check 4 verifies `Delta > |W|` on all 89,769
`(+,+)` tuples of the core at `K <= 16` and on 600 seeded samples with `m`
up to 300 and circuit parameters up to 50.

Theorem A excludes all 79,628 `(+,+)` cyclic words in the canonical cover
table, and its proof applies for every m and unbounded K in this stratum.
The other strata require the separate arguments on the closure page.

The mirror stratum `D(C) < 0`, `D(C') < 0` forces `Delta < 0` and is outside
the target; the route is a sign consumer exactly here.

## Theorem B: repeated conductor positive, defect conductor negative

Write `Delta_m` for the cell of `C' C^{m-1}` with the circuit pair fixed.
Since `A` and `K` grow by `k + h` and `k` per step,

    Delta_m = 2^{k+h} Delta_{m-1} + 3^{K_{m-1}} D(C),   K_{m-1} = (m-2)k + k'.

**Theorem B.** Suppose `D(C) > 0 > D(C')`. Positivity of `Delta_m` persists
upward in `m`, `Delta_1 = D(C') < 0`, and the sign threshold
`m* = m*(C, C') := min{ m : Delta_m > 0 }` satisfies `m* >= 2`. If
`Delta_m > 0` and `Delta_m | W` then `m = m*`; in particular the same
holds for a positive cell with `Delta_m | rho(w_{b0})`. Consequently
W-divisibility in this stratum admits at most one positive cell per
circuit pair, and there `0 < Delta_{m*} < 3^{K_{m*-1}} D(C)`.

Proof. Q > 1 gives `Q^{m-1}Q' -> infinity`, so m* exists. For `m > m*`,
`Delta_{m-1} > 0`, so the recursion gives
`Delta_m > 3^{(m-2)k + k'} D(C)`. Here `W = r_{C'} D(C) + r_C |D(C')| > 0` and
`W < 3^{k'} D(C) + 3^{k+k'}`. If `Delta_m <= W` then
`(3^{(m-2)k} - 1) D(C) < 3^k`; as `m >= 3`, `3^{(m-2)k} - 1 >= 3^k - 1`, so
`D(C) < 3^k / (3^k - 1) <= 3/2`, i.e. `D(C) = 1`, i.e. `(k, h) = (1, 1)`
(`2^n - 3^k = 1` with n >= 3 is impossible modulo 8, since
`3^k == 1 or 3 (mod 8)`; n = 2 forces k = 1). Then
`W < 2 * 3^{k'}` while `Delta_m > 3^{m-2+k'}`, forcing `m = 2`, contrary to
`m >= 3`. So `Delta_m > W`, `Delta_m` does not divide `W`, and Lemma 6
excludes `m > m*`. At `m = m*`, `Delta_{m*-1} < 0` gives the displayed bound.
Probe check 5 verifies `Delta > |W|` on all 8,592 above-threshold `(+,-)`
tuples of the core at `K <= 16` and on 600 seeded large samples.

The positive-cell hypothesis is essential. The retained twin control
`C=(3,3)`, `C'=(4,1)` has `Delta_2=-139` dividing `W=3336`, while
`Delta_3=72023>0` and `m*=3`. It therefore disproves the extension of the
threshold conclusion to negative cells (probe check 6).

## The (-,+) stratum: S3 restated with the exact window

Suppose `D(C) < 0 < D(C')`. The same recursion with `D(C) < 0` gives
`Delta_m < 2^{k+h} Delta_{m-1}`, so `Delta_m > 0` forces every earlier
`Delta_{m'} > 0`: this is the route's S3, `m - 1 <= M(k, h, k', h')`,
finiteness per circuit pair, which the sibling evidence checks at `K <= 40`.
Lemma 6 adds a size window. Since
`|W| < 3^{k+k'}(Q'-Q)`, the condition `Delta <= |W|` implies
`3^{(m-2)k} (Q^{m-1} Q' - 1) < Q' - Q`; writing `Q' = Q^{-(m-1)} (1 + eps)`
with `eps = Delta / 3^K`, for `m >= 3` the coefficient of `eps` is positive
and

    eps < (Q^{-(m-1)} - Q) / (3^{(m-2)k} - Q^{-(m-1)}) < (16/13) 3^k / 2^{(m-1)(k+h)},

the last step from `3^k / 2^{(m-1)(k+h)} <= 3^k / 4^{k+1} <= 3/16`. So a
`(-,+)` survivor at `m >= 3` lies in the relative-width window
`Delta < (16/13) 3^{K+k} / 2^{(m-1)(k+h)}`. At `m = 2` the coefficient of
`eps` is `1 - 3^k/2^{k+h} < 0` and the window is vacuous: this is the
mixed-sign two-block cycle word, the classical hard case. Actual hits in
this stratum are excluded here through Hercher's small-m row in the
[uniform closure](uniform_closure.md).

## Residue predicates and CRT as lemmas

Write `s=m-1`, `D=D(C)`, `N=2^{k+h}`, `T=3^k`, and `j=W/Delta`.
The following predicates are necessary for an actual integral hit. R2 and
R3 already follow from `Delta | W`; the full conductor predicate RD
supplies the remaining integrality condition (J).

**R2 (exact 2-adic depth).** The positive block identity shows
`v_2(rho+Delta)=k'`: its first block term has that valuation and each later
term has strictly greater valuation. If `Delta | W`, the integer
`V=N-2^k+T^s j=D(rho/Delta+1)` therefore satisfies `v_2(V)=k'`, since D
and Delta are odd. Equivalently,

    j == (2^{k'}-(N-2^k)) T^{-s}  (mod 2^{k'+1}).

This residue includes the exactness condition, not just divisibility by
`2^{k'}`. It is valid even when rho/Delta is a rational noninteger. Also
`v_2(j)=v_2(W)=:v`, equivalently `j == 2^v (mod 2^{v+1})`.

**R3 (3-adic).** Reducing `W=j Delta` modulo `3^{min(k,k')}` leaves only
the third displayed term of W on the left and `2^A` on the right, giving

    j == 2^{k+k'-A}(2^{h'}-2^h)  (mod 3^{min(k,k')}).

Negative powers of 2 here denote modular inverses.

**RD (full conductor condition).** By (J), an actual hit requires

    j == -r_C T^{-s}  (mod abs(D)).

The inverse exists because D is prime to 3. Reducing `W=j Delta` modulo D
alone gives only this congruence modulo `abs(D)/gcd(D,D(C'))`; that weaker
condition is automatic for W-divisibility and is not equivalent to
ordinary integrality. The full modulus above is retained in the checker.

**CRT interval predicate.** First join the two power-of-two congruences
from R2 and v: their residues must agree modulo the smaller modulus, and
then the stronger one supplies a single residue modulo
`2^{max(k'+1,v+1)}`. This modulus, `3^{min(k,k')}`, and `abs(D)` are pairwise
coprime. The Chinese remainder theorem therefore gives one class `j == c
(mod M)` satisfying all predicates, or an empty set if the two initial
congruences disagree. For a positive cell j has the sign of W, and
`0 < abs(j) <= floor(abs(W)/Delta)`. On that signed integer interval
`[lo,hi]`, a candidate exists exactly when

    c + M ceil((lo-c)/M) <= hi.

A failed compatibility or interval test is consequently a sound exclusion
of a cycle hit. This is an exact symbolic replacement for the former
per-rotation battery, not an assertion that a finite table is a uniform
cover. The proof of [uniform closure](uniform_closure.md) needs only the
magnitude consequence `2^{k'} <= abs(V)` of R2 in its large-m cases.

The negative-sign 17-cycle control passes all predicates at `j=-24`, and
at both circuit descriptions of its cyclic word. The checker also compares
the CRT interval test with direct signed-integer enumeration on bounded
inputs. None of these author checks confers independent verification.

## Cover table and transport

`evidence/wronskian_transfer/main.py` regenerates `output/cover_table.json`
from the bounded-K core (`K <= 16` under the tail cap) and the parameter
box (`m <= 8`, `k,h <= 6`, `abs(kappa),abs(eta) <= 4`). The domains overlap;
the table takes their union and records each row's domain membership.

Rows are cyclic words, not rotations or raw circuit descriptions. For
m >= 3 the repeated circuit is unique. At m = 2, swapping C and C' merely
rotates the word, so the lexicographically smaller ordered pair is used.
The blocks themselves are determined by the letters greater than 1 and
the intervening runs of 1's. These facts prove that the canonical keys
identify precisely the cyclic words in this family. Lemma 2 transports
each certificate across all b0 of its word.

The generated table records the conductor stratum, Theorems A and B,
Wronskian size survival, signed CRT/residue survival, W-divisibility, and
actual carry divisibility. Its exact counts are checked against the
retained parameter specification; they are measurements of the proved
predicates, not a proof of the unbounded target. The uniform sign/m cover
is proved separately on [the closure page](uniform_closure.md).

Full-mode counts, recomputed from the exact domain specification:

| Cyclic words | Core words | Box words | Overlap | A exclusions | B exclusions | Size survivors | CRT survivors | W-divisible | Carry-divisible |
| ------------ | ---------- | --------- | ------- | ------------ | ------------ | -------------- | ------------- | ----------- | --------------- |
| 97,127 | 91,834 | 10,131 | 4,838 | 79,628 | 9,747 | 5,136 | 0 | 0 | 0 |

The size survivors have m=2 in 5,101 rows, m=3 in 34, and m=4 in one.
The raw input descriptions number 111,093 in the core and 10,598 in the
parameter box; they are not added and called distinct cyclic words.

## Necessary set and completed composition

Keep the useful intermediate set

    E = { (C,C',m): D(C)D(C') < 0, Delta_m > 0, Delta_m | W(C,C') }.

Every cycle hit lies in E by Theorem A and Lemma 6. Theorem B restricts its
positive/negative part to the first positive cell, and S3 gives a finite
m range for each fixed negative/positive pair. The uniform closure proves
that E has no members with m >= 92, using L328 width control together with
R2. For m <= 91, Hercher excludes actual cycle hits. It does not, without
the additional full conductor condition (J), assert that this larger
necessary set E is empty.

In particular, neither E's m = 2 slice nor every m <= 91 member may be
identified with a cycle merely from W-divisibility. No converse was proved
by the transfer alone. No theorem about the size of E is inferred from
Dirichlet approximation. The composition on the closure page supplies a
complete candidate proof of the full family target, at author-recorded standing.

The held inputs and their exact source qualifications are stated there:
L328 is tier 1; Hercher's Theorem 23 is used as published at claims-checked
library standing. L587 has tier 0 and is unused. The proof requires independent
scrutiny before any higher standing is claimed. The family target is
carded as
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717]] (proved,
tier 0, author-recorded), whose proof composes these pages.
