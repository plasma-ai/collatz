---
name: theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof
title: Proof of L83 (asymptotic size floor at 0.84)
desc: |
  Proof of L83 (asymptotic size floor at 0.84): witness arithmetic
  (the S_V witness is odd, m'' = (3m+1)/2 = T(m) = C^2(m) == 2 mod
  3), the two-case predecessor bridge at the T-target m'', then two
  literature consumptions from Krasikov-Lagarias 2003: Thm 6.1 for
  the ineffective unconditional leg (b), Thm 2.2's scale-free form
  for the effective B_div-conditional leg (c).
tags: []
sources: []
created: 2026-07-23T21:18:13Z
updated: 2026-07-23T21:18:13Z
---

# Proof of L83 (asymptotic size floor at 0.84)

***

Setting and notation as in the
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|claim statement]]:
C is the charter map (C(n) = n/2 for even n, 3n + 1 for odd n), T the
shortcut map (T(n) = n/2 for even n, (3n + 1)/2 for odd n), B the
C-defined bad set, N_B(x) = #(B cap [1, x]), V = 2^68 the verified
convergence floor, sigma_T(n) the least k >= 1 with T^k(n) < n
(infinity if none), S_V = {m > V : sigma_T(m) = infinity},
B_div the divergent part of B, and pi_a, pi*_a the Krasikov-Lagarias
T-counting objects (pi*_a <= pi_a, so any lower bound on pi*_a is a
fortiori one on pi_a).

Inputs consumed:

- [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] parts (a)
  (forward closure: for n > 1, n in B iff C(n) in B), (b) (floor:
  every B-orbit value exceeds V = 2^68, resting on Barina's verified
  computation), (c) (divergence is inherited along an orbit and
  divergent T-orbits are unbounded), and (d) (every B-orbit passes
  through a minimum which lies in S_V; in particular B nonempty
  implies S_V nonempty).
- [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|Krasikov-Lagarias
  2003]] (Acta Arith. 109; arXiv math/0205002; map T throughout): Thm 6.1
  (general-target ineffective floor) for part (b); Thm 2.2 (scale-free LP form)
  plus the Table 2 k = 11 feasible point for part (c), with the numeric-LP
  provenance flag stated in the claim.

No other in-tree claims are consumed. In particular
[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] is not
(Remark 2).

## Step 1: witness arithmetic

B nonempty gives, by L9(d), an orbit-minimum witness m in S_V; every
S_V element exceeds V by definition, so m > V. If m were even,
T(m) = m/2 < m would give sigma_T(m) = 1, contradicting
sigma_T(m) = infinity; so m is odd. Then C(m) = 3m + 1 (odd rule),
C(3m + 1) = (3m + 1)/2 (even rule; 3m + 1 is even since m is odd),
and T(m) = (3m + 1)/2 by T's odd rule. Hence

    m'' := (3m + 1)/2 = T(m) = C^2(m),   an integer.

Size: m'' = (3m + 1)/2 > (3V + 1)/2 > V > 4. Residue: 3m + 1 == 1
(mod 3), and 2 m'' = 3m + 1 gives 2 m'' == 1 (mod 3); since 2 is its
own inverse mod 3, m'' == 2 (mod 3). In particular 3 does not divide
m''. (Parity of m'' is NOT determined: m'' is even exactly when
m == 1 (mod 4), and both witness classes occur -- so the literature
input must, and does, cover even targets.)

## Step 2: m'' lies in B

m in S_V is a B-orbit value (L9(d) supplies it as an orbit minimum of
a bad orbit; membership in B follows since a value on a never-reaching-1
C-orbit has itself a never-reaching-1 C-orbit), and B is
C-forward-closed (L9(a)), so m'' = C^2(m) in B.

## Step 3: T-predecessors of m'' lie in B

The bridge law: every T-iterate of n is also a C-iterate of n. For
even n, T(n) = C(n); for odd n, T(n) = (3n + 1)/2 = C(C(n)) -- T
fuses the odd C-step with the following halving, so the T-orbit
values of n form a subsequence of the C-orbit values of n.

Let n have T^j(n) = m'' for some j >= 0, and suppose toward a
contradiction that n's C-orbit contains 1. By the bridge law the
C-orbit of n visits m'', say C^s(n) = m''; and C^t(n) = 1 for some t.

- If t >= s: 1 = C^t(n) = C^{t-s}(C^s(n)) = C^{t-s}(m''), so the
  C-orbit of m'' contains 1, contradicting m'' in B (Step 2).
- If t < s: m'' = C^s(n) = C^{s-t}(C^t(n)) = C^{s-t}(1), so m'' lies
  on the forward C-orbit of 1, which is the cycle {1, 4, 2}; but
  m'' > 4 by Step 1. Contradiction.

So n in B. Every n counted by pi_{m''}(x) is therefore a B-element
<= x:

    N_B(x) >= pi_{m''}(x)   for every real x.

This proves (a). The case split consumes only the composition law
C^{u+v} = C^u o C^v and the explicit trivial cycle -- the same
two-case skeleton as L81's Step 3, re-run here for the T-target m''
rather than the C-target m' = 3m + 1. The anchor m'' is a design
choice, not forced: m'' is the value lying ON the witness's own
T-orbit (T skips 3m + 1 for odd m), which keeps Step 2 a one-liner;
anchoring the count at m' = 3m + 1 would also work (3 does not divide
m' for odd m, and the identical two-case argument puts the
T-predecessors of m' in B). The bridge works at orbit-value level and
needs no word/substitution machinery.

## Step 4: consume Thm 6.1 (general B -- part (b))

[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov-Lagarias
Theorem 6.1]] (held arXiv:math/0205002v1, printed/file page 16;
statement claims checked, source proof not verified), general-target
form: for each positive a with 3 not dividing a,

    pi_a(x) >= x^{0.84}   for all x >= x_0(a),

with x_0(a) unspecified (ineffective as published). The hypothesis is
exactly "positive a ≢ 0 (mod 3)" -- no parity, size, or cycle
condition. Step 1 supplies 3 not dividing m'', so with (a):

    N_B(x) >= pi_{m''}(x) >= x^{0.84}   for all x >= x_0(m'').

This proves (b). The statement is single-root by design: nothing
claims uniformity of x_0 over roots, and none is needed for a
"nonempty B forces growth" conclusion. Since (a) holds for all real
x, the composition introduces no threshold slippage: the quantifier
order is exists x_0 (depending on m''), forall x >= x_0, exactly as
imported.

## Step 5: consume Thm 2.2's scale-free form (B_div branch -- part (c))

Suppose B_div is nonempty and take the witness m to be the minimum of
a divergent C-orbit (L9(d) supplies the minimum; all C-iterates --
hence all T-iterates -- of the orbit minimum stay >= m, so
sigma_T(m) = infinity, and m > V by L9(b); so m in S_V, and Steps 1-3
apply to it). Divergence is inherited along the orbit (L9(c)), so
m'' = C^2(m) lies on a divergent C-orbit, and its T-orbit -- a
subsequence of C-orbit values, unbounded by L9(c) -- is injective and
unbounded: m'' lies in NO T-cycle.

[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Theorem 2.2 and its phi/LP definitions]]
are in the held arXiv:math/0205002v1, printed/file pages 3-5. The
system is introduced for k >= 2, with 1 <= lambda <= 2, and the theorem
ranges over m in [3^k], meaning m == 2 (mod 3). Its direct statement is
phi_k^m(y) >= Delta_1 c_k^m lambda^y for all y >= 0, where
Delta_1 = 1/(4 max c_k^m), conditional on a feasible solution.

The extraction is partially covered because the printed phi modulus
and auxiliary LP indices conflict with adjacent definitions. The
canonical page preserves those conflicts and labels the contextual
reading used by the following substitution. The earlier audit remains
about its original import. This extraction does not claim that the
earlier record reconciles these conflicts or independently accepts the
new library pages. The source proof and numerical feasible point are
not verified by the extraction.

The target conditions needed for the direct application are
m'' == 2 (mod 3) and exclusion from every T-cycle. The target
construction must supply both; membership in an arbitrary nonzero
class modulo 3 is not the theorem's stated domain. The bound below
uses the principal constraint c_k^m >= 1, without requiring a
class-specific coefficient value, and retains the feasible-solution
and textual qualifications above. For the single target a = m'':

    pi*_{m''}(2^y m'') >= Delta_1 c lambda^y >= (1/(4 C_max)) lambda^y
    for all y >= 0,

using c >= 1 and max c_k^m <= C_max (so Delta_1 = 1/(4 max c_k^m)
>= 1/(4 C_max)) at the k = 11 feasible point.
Substituting x = 2^y m'' (real y >= 0 <=> real x >= m'') and
lambda^y = (x/m'')^{log2 lambda} exactly:

    pi*_{m''}(x) >= (1/(4 C_max)) (x/m'')^{gamma_11}
    for all real x >= m'',

with gamma_11 = log2(1.7922310) and reported C_max = 98.4009647
from [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2's k = 11 numerical data]]
(printed/file page 16). The parameter and objective values are
consumed at numeric-LP grade as flagged in the statement; the table
is not an exact feasible-vector or rounding-error certificate. With pi_{m''} >= pi*_{m''} and (a), this proves (c).

The CYCLE EXCLUSION is where the conditionality bites and why (c) is
conditional on B_div: if B = B_cyc only, the S_V witness may be a
nontrivial T-cycle minimum, m'' then lies IN a T-cycle, and Thm 2.2's
infimum excludes exactly that target -- (c)'s route is honestly
closed there, and general B keeps only (b). Not a vacuous caveat: the
verified cycle-exclusion state does not exclude nontrivial cycles
above V, so the B_cyc branch is live until no-cycles is a theorem.

## Remarks

1. **Sign ledger (bridge vs input).** The bridge (Steps 1-3) is
   sign-blind: the 3n-1 twin of the arithmetic works, with
   m'' = (3m - 1)/2 == 1 (mod 3), fertile. The K-L input is
   3x+1-specific literature (difference inequalities on the +1
   tree). The claim inherits its +1-specificity entirely from the
   cited theorems: the bridge is covariant counting; the literature
   bound rides on genuine +1 structure.
2. **Why not cite L81 and rescale?** L81's floor is anchored at the
   C-target m' = 3m + 1, which T can skip (Step 3 note); K-L's count
   is a T-count. Re-running the three-step bridge at m'' = T(m) is
   shorter and keeps the dependency list minimal: L9 plus literature
   -- no other in-tree claim is consumed.
3. **What L83 adds.** The strongest exponent on record in this corpus for the
   "nonempty B is large" shape (0.84, vs L81's certified 9/40 and L104's
   certified 27/64), at the honest price named in the statement: T-count
   bridging, ineffective threshold in general, cycle-exclusion split, and
   numeric-LP constants on the effective branch. It also makes the exponent
   ladder's stakes concrete: closing the gap between the in-tree certified 27/64
   and the literature 0.84 (K-L's own k-ladder reaches gamma_3 ~ 0.61 already at
   k = 3) is the natural successor line, recorded on
   [[research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder/_index|L81's
   theta_ladder door]].
