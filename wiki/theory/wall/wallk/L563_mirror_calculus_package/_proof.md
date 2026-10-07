---
name: theory/wall/wallk/L563_mirror_calculus_package/_proof
desc: |
  Proof for L563: the follower congruence both directions (prefix
  integrality, no even intermediate); the shifted SI identity, its
  telescope and tight Q_w bound; the end-class unit and forced
  backward reconstruction with excess-pattern repair; the LD tail
  from the injection; the departure kernel with its mod-32 failures;
  the Gibbs weak-duality lemma with rational certificate; and the
  general-c_0 tails from letterwise carry bounds, with the
  wider-alphabet failure of the binary-strength form.
tags: []
sources: []
created: 2026-07-27T12:31:08Z
updated: 2026-10-07T19:29:11Z
---

# theory/wall/wallk/L563_mirror_calculus_package/_proof

[[theory/wall/wallk/L563_mirror_calculus_package/_index|..]]

***

Throughout, `A_i`, `A`, `c_w`, `Phi_w`, `r_w`, `x_end`, `gamma_w` and `Q_w` are
as in the claim statement, and the carry's splitting identity is

```
c_{us} = 3^|s| c_u + 2^(A_u) c_s                                        (S)
```

for a prefix `u` and suffix `s`, immediate from the summand rule.

## (a) The follower class

**Forward.** If `x` realizes `w` with exact valuations, induction on the letters
gives `Phi_w(x) = x_end` with `x_end` odd, i.e.
`3^tau x + c_w == 2^A (mod 2^(A+1))`.

**Converse.** Assume the congruence. Fix `i` and let `u` be the
length-`i` prefix, `s` the rest. By (S), `3^tau x + c_w = 3^(tau-i)(3^i x + c_u) +
2^(A_i) c_s`. Reduce modulo `2^(A_i)`, which divides `2^A`: the left side and
the last term vanish, and `3^(tau-i)` is a unit, so `2^(A_i)` divides
`3^i x + c_u`. Hence every formal prefix endpoint `y_i = (3^i x + c_u)/2^(A_i)`
is an integer.

Next, `3 y_i + c = 2^(a_{i+1}) y_{i+1}` — again by (S), applied to appending the
single letter `a_{i+1}` — so `3 y_i + c` is even, so `y_i` is odd, for every
`i < tau`; and `y_0 = x` is odd by hypothesis. Therefore
`v_2(3 y_i + c) = a_{i+1}` **exactly** whenever `y_{i+1}` is odd, which covers
`i + 1 < tau`; and `y_tau = x_end` is odd because of the extra bit in the
congruence. So all prescribed valuations are exact.

On the mirror `c = -1`, positivity also holds: exact valuation `a` plus
`3 y_i - 1 > 0` gives `3 y_i - 1 = 2^a * odd >= 2^a`, so `y_{i+1} >= 1`.

**The class and its least member.** `c_w` is odd, so the congruence solves for a
single class `3^(-tau)(2^A - c_w)` modulo `2^(A+1)`, necessarily odd. The
solution set is exactly that class, so its least positive representative `r_w`
is the least positive exact follower, and `x_end = (3^tau r_w + c_w)/2^A`.

## (b) SI (c = +1 throughout this clause)

The clause is scoped to the plus side: on the mirror `c = -1` the carry
flips sign and the telescope below fails already at the one-letter word
`(1)`, where `Q_w = -1 + 2 - 3 = -2 < 0`. At `c = +1`: shifting both odd
values by 1 in `2^A x_end = 3^tau r_w + c_w` gives the exact
integer identity `2^A(x_end + 1) = 3^tau(r_w + 1) + Q_w` with
`Q_w = c_w + 2^A - 3^tau`; expanding and telescoping the carry sum gives
`Q_w = sum_i 3^(tau-i)(2^(a_i) - 2) 2^(A_{i-1})`, visibly `>= 0` because
`a_i >= 1`. Taking base-2 logarithms and rearranging,

```
delta_2 - delta_3 = log_2(1 + Q_w/(3^tau (r_w+1))) + log_2(1 + 1/r_w) = eps_w,
```

a **sum**; equivalently `2^(eps_w) = (3^tau(r_w+1) + Q_w)/(3^tau r_w)`, which is
the form the evidence checks without logarithms.

**The window.** With `b_i = 2^(A_i)/3^i`, the same telescoping gives

```
Q_w/3^tau = b_tau - 2/3 + (1/3) sum_{i<tau} b_i.                        (T)
```

The prefix condition `A_i <= i log_2 3 + 2` says `b_i <= 4`, so the right side of
(T) is at most `(4 tau + 6)/3`, which is at most `2 tau` for `tau >= 3`. For
`tau = 1, 2` the bound also holds, but *integrality of the exponents is what
makes it hold* and must be used: at `tau = 1` the condition admits only
`a_1 <= 3`, so `b_1 <= 8/3` rather than the 4 the general step allows (with
`b_1 = 4` the claim would fail, `10/3 > 2`); at `tau = 2` the *prefix* clause is
what excludes `(4,1)`, whose `Q_w/9 = 42/9` exceeds `4`. Both cases are finite
and are checked exhaustively.

Given `Q_w/3^tau <= 2 tau` and `r_w + 1 >= 2`, the first logarithm is at most
`log_2(1 + tau)` and the second at most 1, giving
`0 <= eps_w <= log_2(1 + tau) + 1`. The step `Q_w <= 2 tau 3^tau` is tight:
`tau = 1`, `a_1 = 3` gives `Q_w = 6 = 2 * 1 * 3`.

## (c) The end class and its injection

Reducing `2^A x_end = 3^tau x + c_w` modulo `3^tau` gives
`x_end == c_w 2^(-A) = gamma_w`. Only the `i = tau` summand of `c_w` survives
modulo 3, so `c_w == c 2^(A_{tau-1})` is nonzero and `gamma_w` is a unit.

At `c = +1` (the scope of the peel), (S) applied to the last letter gives
`c_w = 3 c_{w''} + 2^(A_{tau-1})`, so
`2^(a_tau) gamma_w == 3 gamma_{w''} + 1 (mod 3^tau)`; integrality forces
`2^(a_tau) gamma_w == 1 (mod 3)`, and `2 == -1 (mod 3)` turns this into a parity
condition on `a_tau`. On `{1,2}` that determines `a_tau`, and iterating peels
every letter — so `w` is recovered from `gamma_w` at fixed `tau`.

On wider alphabets the parity condition determines only `bar(a_tau)`; the
smallest collision is `gamma_{(1)} = gamma_{(3)} = 2` modulo 3. Adjoining the
excess pattern `e_i = (a_i - bar(a_i))/2` restores determinacy:
`bar(a_i)` is forced as above and `a_i = bar(a_i) + 2 e_i`, so the same peeling
reconstructs `w`. Hence `w -> (gamma_w, (e_i))` is injective.

## (d) The LD tail

Let `w` be binary, prefix drift-subcritical at `c_0 = 2`, with
`delta_2(w) >= T`. By (b), `delta_3(w) >= T - (log_2(1+tau) + 1)`, so

```
x_end + 1 <= 2^(tau log_2 3 + 1 + log_2(1+tau) + 1 - T).
```

By (c), `w -> x_end` is injective at fixed `tau` (as `x_end` determines
`gamma_w`), so the count of such `w` is at most the count of positive **odd**
integers below that bound, namely `1 + 2 (1 + tau) 3^tau 2^(-T)`.

## (e) The departure kernel, and two refinements where it fails

`v_2(x+1) = 2` is `x == 3 (mod 8)`, so `x + 5 = 8u` and `e = 3 + v_2(u)`. With
`u` 2-adically uniform, `P(k >= j) = P(v_2(u) >= 3j - 2) = 4 * 2^(-3j)`. At
fixed `k`, `e in {3k+1, 3k+2, 3k+3}` with relative measures `4 : 2 : 1`; and
`q = 2^(e - 3k - 1) * odd`, so `e = 3k+1` gives `L`, `e = 3k+3` gives
`q == 4 (mod 8)`, i.e. `S`, and `e = 3k+2` gives `q == 2 (mod 4)`, which one
further uniform digit splits evenly between `X` and `x`. (The case
`q == 0 (mod 8)` cannot occur, since `e <= 3k+3`.) Normalizing `4:1:1:1` gives
`(4/7, 1/7, 1/7, 1/7)`.

**Refinement failures.** `x == 11 (mod 32)` forces `x + 5 == 16 (mod 32)`,
hence `v_2(x+5) = 4` exactly, hence `e = 4`, `k = 1` and `q = (x+5)/16` odd —
class `L`, with probability 1. Likewise `x == 27 (mod 32)` forces `e >= 5`, so
at `k = 1` only `e = 5, 6` occur, in ratio `2 : 1`, and the class law is
`(0, 1/3, 1/3, 1/3)`. So the kernel fails on these two refinements of
`x == 3 (mod 8)`, and the uniformity hypothesis is load-bearing there. No
stronger irreducibility is claimed: some proper 2-adic refinements preserve the
kernel (refining by the normalized odd part mod 8 halves every `(k, class)`
cylinder).

## (f) Weak duality and the Gibbs certificate

**Lemma.** Fix `theta > 0`, `lambda >= 0`, and put
`Z(theta, lambda) = sum_b 2^(-theta A_b + lambda drift_b)`. If
`Z(theta, lambda) <= 1` then every probability vector `p` with
`Abar(p) < infinity` and `drift(p) >= 0` satisfies `H(p) <= theta Abar(p)`.

*Proof.* Write `f_b = -theta A_b + lambda drift_b`. By Jensen's inequality
(equivalently, nonnegativity of the Kullback–Leibler divergence from `p` to the
Gibbs measure proportional to `2^(f_b)`),

```
H(p) + sum_b p_b f_b = sum_b p_b log_2 (2^(f_b) / p_b) <= log_2 Z <= 0,
```

so `H(p) <= -sum_b p_b f_b = theta Abar(p) - lambda drift(p) <= theta Abar(p)`,
the last step using `lambda >= 0` and `drift(p) >= 0`. Dividing by `Abar(p) > 0`
and taking the supremum gives `theta* <= theta`. QED

**The closed form.** On the stated alphabet, with `L = log_2 3`,
`s = theta + lambda` and `t = 2^(-s) < 1`, the two infinite families are
geometric:

```
Z = 2^(-3 theta + lambda (2L - 3))
  + 2^(lambda L)                      t^2/(1 - t)
  + 2^(-theta + 2 lambda L - lambda)  t^3/(1 - t).
```

Every term is increasing in `L` and in `t`, so replacing each by a rational
upper bound gives a rational upper bound for `Z`.

**The certificate.** At `theta = 449/1250` and `lambda = 1997017/500000`, using
`log_2 3 <= 1584963/1000000` (audited by the single integer inequality
`2^1584963 >= 3^1000000`) and rational bounds for `2^x` from the exponential
series with explicit tail remainders,

```
Z <= 249997656895900844623021127653 / 250000000000000000000000000000
   < 0.99999063 <= 1,
```

so `theta* <= 0.3592`. The bound is essentially optimal for this alphabet: the
saddle value is `0.359194...`, and `theta = 0.35919` admits no certificate.

## (g) The general-`c_0` tails, letterwise

Write (b)'s summand identity normalized: `Q_w/3^tau = sum_i q_i` with
`q_i = 3^{-i}(2^{a_i} - 2) 2^{A_{i-1}}`. Each summand obeys

```
q_i <= 2^{A_i}/3^i = b_i <= 2^(c_0),
```

the last step being the prefix condition at index `i` — no integrality, no
small-`tau` cases. Summing, `Q_w/3^tau <= tau 2^(c_0)` on every exponent
alphabet. On the binary alphabet the letters split: `a_i = 1` gives `q_i = 0`
exactly, and `a_i = 2` gives `q_i = 2 * 2^{A_{i-1}}/3^i = b_i/2 <= 2^(c_0-1)`,
so `Q_w/3^tau <= tau 2^(c_0-1)`.

With `r + 1 >= 2` and `r >= 1` in (b)'s sum form, the first logarithm is at
most `log_2(1 + tau 2^(c_0-1))` (any alphabet) or `log_2(1 + tau 2^(c_0-2))`
(binary), and the second at most 1 — the two windows `eps_X(tau, c_0)` and
`eps(tau, c_0)`. The two tails then follow exactly as in (d): `delta_2 >= T`
puts `x_end + 1` below `2^(tau log_2 3 + 1 + eps - T)`; on `{1,2}` the map
`w -> x_end` is injective at fixed `tau` by (c), and counting positive odd
integers gives the binary tail; on a general alphabet, at a FIXED excess
pattern `(e_i)` the map `w -> x_end` is again injective by (c)'s repaired
injection, there are `binom(tau+E-1, tau-1)` patterns with `sum e_i = E`, and
each contributes at most `1 + 2^(tau log_2 3 + eps_X - T)` words.

The binary-strength bound fails on wider alphabets, so the one-bit enlargement
is not slack: for `c_0 >= 3` the single-letter word `(c_0 + 1)` satisfies the
prefix condition (`c_0 + 1 <= log_2 3 + c_0`), yet

```
Q_w/3 = (2^(c_0+1) - 2)/3 > 2^(c_0-1)    <=>    2^(c_0-1) > 2,
```

i.e. for every `c_0 >= 3`; at `c_0 = 3` the witness is `(4)` with
`Q_w = 14 > 12`. At `c_0 = 2` the same comparison degenerates to equality of
exponents and the failure disappears — which is why (b)'s every-alphabet
window at `c_0 = 2` could carry the binary-strength constant.

## Evidence

[[theory/wall/wallk/L563_mirror_calculus_package/evidence/_index|evidence]] brute-forces
the follower class over every odd residue with no lifting recursion, checks the
SI identity, `Q_w >= 0`, the telescope (T), the tight `Q_w` bound and the exact
`eps` window on a wide length/alphabet grid, checks the LD tail against its own
right-hand side at every threshold, counts the departure classes exactly and
exhibits the refinement failures of (e), and produces the certificate of (f)
in exact rational arithmetic.
