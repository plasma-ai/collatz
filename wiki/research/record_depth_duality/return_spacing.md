---
name: research/record_depth_duality/return_spacing
desc: |
  Same-future return counts, finite exclusions, exact-return cancellation and the unresolved weighted visit estimate.
tags: []
sources: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# research/record_depth_duality/return_spacing

***

The maps and critical language are those of
[[theory/models_computation/L7967_critical_square_gap_cycles/_index|the square-return question]].
All new deductions here are author-recorded. They do not supply a
quantitative confinement rate.

## Same-future states and short returns

For k=ceil(log3(M+1)), there are k+1 critical k-factors. Each has at
most alpha k+1 B's and exactly 3^(#B) admissible residue classes modulo
3^k. Since M<3^k, the number S of pairs (d,f), with 1<=d<=M and d
surviving f, obeys

    S <= (k+1) 3^(alpha k+1).

If each pair appears at most V_k(M) times on a confined path of n
steps, then n-k+1<=V_k(M) S. This proves the count with
the stated short-path convention.

If one such pair occurs at times a and a+p with p<=k, equal future
words give period p on a driver interval of length p+k>=2p. Equal
integer values give G_w(d)=d for its length-p prefix w. If w=v^r,
then vv is critical and G_v^r(d)=d. Both elementary G maps are strictly
increasing on their integer domains. Hence any finite periodic point
of G_v is a fixed point: G_v(d)>d or G_v(d)<d would give a strictly
monotone finite orbit. This justifies reducing integer periodic points to fixed points.

The signed rational fixed points are not all periodic points on Z_3. In the native rational residue extension,

    4/7 --B,delta=-1--> 3/7 --B,delta=0--> 4/7

is a nonfixed two-cycle. The integer order argument does not apply in
Z_3. The fixed-point formula is correct for fixed points; the finite
ordinary-integer tests remain valid after this distinction is made.

## Linear walks on ordinary near-returns do not decide exact returns

For any finite critical factor choose delta=+1 at every B and zero at
every A. The exact signed-residue construction selects a native integer
class modulo 3^p. A sufficiently large positive representative gives a
positive ordinary-integer path with these corrections. Then

    b <= W < 2b.

Along lower rational approximants to alpha, its pure return multiplier
tends to one. By choosing a representative at least 3^p, the relative
native displacement tends to zero, while W remains linear in p.
All these finite paths are confined to some finite integer interval;
mere ordinary integrality and finite confinement do not exclude them.

The exact first tests with least representatives include p=665,
an input of 1054 bits, W/p approximately 0.7209873, and relative
endpoint displacement approximately -0.0000436532. The native guards
and corrections, not those decimal summaries, are checked exactly.

Thus a cancellation estimate for arbitrary segments, or even for
relative near-returns, is false. The proposed cancellation bound W is only
about *exact* returns. It is not refuted by these examples. Conversely,
the absence of exact returns above three in the tested boxes means
that fitting long-survivor correction data supplies no evidence for W
on its intended nontrivial domain.

The exact W obligation is still the signed-divisibility problem

    (3^p-2^s) | N_delta,

with a bound stronger than the absolute-coefficient estimate at those
integer solutions. No cancellation law for that selected set was proved.

## What a return-spacing argument actually needs

Suppose every repeated pair (d,f) on the confined path is separated by
at least g(d). For the set Sigma_k(M) of all admissible pairs define

    rho_k(M) = sum_((d,f) in Sigma_k(M)) 1/g(d).

The exact counting inequality is

    n-k+1 <= |Sigma_k(M)| + n rho_k(M).

If rho_k(M)<1, it gives

    n <= [k-1+|Sigma_k(M)|]/[1-rho_k(M)].                     (V1)

For an o(M) conclusion the denominator must stay sufficiently away
from zero. The numerical exponent comparison alpha<1/(1+beta) is
not by itself a proof of this weighted estimate: multiplicity of future
words and concentration at small d must both be controlled.

Bounded type of alpha is also unproved and is not supplied by the
held Rhin bound. Therefore a W/bounded-type/distribution argument remains a conditional heuristic until a precise sufficient
bound such as (V1)'s premise is established. No all-integer visit estimate
is obtained here.

## The phase-only shortening repair fails in its relaxed domain

The true phase constraint alone does not turn a long same-future return
into a short native return. In the phase-zero critical word the length-12
factor BBABABBABABA occurs consecutively at positions 29 and 46, with
gap 17. The intervening driver is

    BBABABBABABABBABA.

Its native rational residue extension has a positive return at
288096326/5077565 with all 17 intermediate values distinct. Hence it
has the same 12-letter future and no shorter value return. The check
constructs the pole and verifies every ternary residue guard exactly.

This is not an integer counterexample to the desired long-return
statement. It shows why a phase recurrence or three-distance argument
plus native 3-adic guards is insufficient: the missing ingredient must
exclude the nonintegral pole at the prescribed ordinary state.



## What the finite certificate supplies

[[theory/models_computation/L7964_critical_return_exclusions/_index|The complete certificate]]
excludes all critical integer returns above three of length below 14936,
and all primitive critical-square cycles below length 190537. The
[[theory/models_computation/L7965_balanced_gap_annular_reduction/_index|annular reduction]]
offers a different all-period attack. Neither result controls longer
same-state returns, proves the weighted inequality, or yields logarithmic
gap survival. The named rational and near-return examples are replayed by
the [[research/record_depth_duality/evidence/_index|exact evidence]].
