---
name: theory/g0_cycles/L86_rung_word_octave_law/_proof
desc: |
  Proof of L86: the exact log-grid identity for the odd elements of
  the rung-word rational cycle (prefix sums are floors, the
  full-sweep bijection, the monotone correction with closure value
  delta), the circularity-free per-term bound via the closure sum,
  the element-sum and grid-sum enclosures, and their assembly into
  the octave and absolute-location bounds with the floor corollary.
tags: []
sources: []
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T20:18:18Z
---

# theory/g0_cycles/L86_rung_word_octave_law/_proof

[[theory/g0_cycles/L86_rung_word_octave_law/_index|..]]

***

Conventions are those of the statement: theta = log2 3; (n, k) a
ladder rung with k >= 2 (odd j, k = q_j + t q_{j+1},
0 <= t <= a_{j+2} - 1, n = n_min(k) = p_j + t p_{j+1}, in the
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]] parametrization);
delta = n - k theta in (0, 1) the log2-unit margin and
delta_nat = delta ln 2 its natural-log form; D = 2^n - 3^k > 0;
x* = k / (3 delta_nat); tau = 2^delta - 1 = D / 3^k, an exact
rational in the rung integers. The rung word has letters
c_i = floor((i+1) n / k) - floor(i n / k) >= 1 for 0 <= i <= k - 1,
and the parity word s of length n writes, for each i in order, one
odd step followed by c_i - 1 even steps. Realization is cited from
L6, the cycle algebra package: every parity word is realized by an
exact rational T-cycle (shortcut map T, odd step (3x+1)/2), here
x_0 = rho(s) / D with odd elements x_i = y_i / D, where y_0 = rho(s)
and y_{i+1} = (3 y_i + D) / 2^{c_i}, every y_i a positive odd
integer, closing at y_k = y_0. Logs: u_i = log2 x_i;
E_i = sum_{l < i} log2(1 + 1/(3 x_l)) for 0 <= i <= k, so E_0 = 0.

## S1 (word prefix sums are floors)

Let sigma_i = c_0 + ... + c_{i-1} (sigma_0 = 0) be the position of
the i-th odd step. The sum telescopes:
sigma_i = floor(i n / k) - floor(0) = floor(i n / k). In particular
sigma_k = n. Every c_i >= 1: since n > k,
(i+1) n / k > i n / k + 1 >= floor(i n / k) + 1, and a real
exceeding the integer floor(i n / k) + 1 has floor at least
floor(i n / k) + 1, so consecutive floors strictly increase. QED S1.

## S2 (gcd(n, k) = 1 at every rung; the grid is a full sweep)

With j odd and the unimodular relation
p_{j+1} q_j - p_j q_{j+1} = (-1)^j = -1 (classical
continued-fraction identity, in the L46 conventions):

    q_{j+1} n - p_{j+1} k
      = q_{j+1} (p_j + t p_{j+1}) - p_{j+1} (q_j + t q_{j+1})
      = q_{j+1} p_j - p_{j+1} q_j = +1.

Any common divisor of n and k divides the left side, hence divides
1: gcd(n, k) = 1. Therefore i -> m_i = i n mod k is injective on
{0, ..., k-1} (i n = i' n mod k forces k | (i - i') n, and
gcd(n, k) = 1 forces k | i - i'), hence a bijection. QED S2.

## S3 (exact integer element formula)

By induction on i:

    y_i 2^{sigma_i} = 3^i y_0 + D R_i,
    R_i = sum_{l < i} 3^{i-1-l} 2^{sigma_l}.

Base i = 0: sigma_0 = 0, R_0 = 0. Step: y_{i+1} = (3 y_i + D) /
2^{c_i} and sigma_{i+1} = sigma_i + c_i give
y_{i+1} 2^{sigma_{i+1}} = 3 (y_i 2^{sigma_i}) + D 2^{sigma_i} =
3^{i+1} y_0 + D (3 R_i + 2^{sigma_i}) = 3^{i+1} y_0 + D R_{i+1}.
Positivity and oddness of every y_i, and closure y_k = y_0, follow
from the cited L6 realization (x_0 = rho(s) / D > 0 with D odd, and
the T-orbit of x_0 has parity vector exactly s and closes); the
evidence re-asserts both stepwise.
The i = k instance combined with closure and S1 reads
y_0 2^n = 3^k y_0 + D R_k, i.e. R_k = y_0 = rho(s). QED S3.

## S4 (log identity, monotone correction, closure value)

From y_{i+1} = (3 y_i + D) / 2^{c_i}, dividing by D:
x_{i+1} = x_i (3 + 1/x_i) / 2^{c_i}, so

    u_{i+1} = u_i + theta - c_i + log2(1 + 1/(3 x_i)),

using 3 + 1/x = 3 (1 + 1/(3x)) and log2 3 = theta. Summing from 0
to i - 1 and applying S1:

    u_i = u_0 + i theta - sigma_i + E_i .

Each summand of E_i is positive (x_l > 0), so E is strictly
increasing in i. At i = k: sigma_k = n and u_k = u_0 (closure), so
0 = k theta - n + E_k, i.e. E_k = n - k theta = delta. Finally

    i theta - sigma_i = i theta - floor(i n / k)
      = {i n / k} - i (n/k - theta) = m_i / k - (i/k) delta,

since n - k theta = delta. This is (i); the perturbation
p_i = E_i - (i/k) delta has both terms in [0, delta], so
p_i in [-delta, delta]. QED S4 and (i).

## S5 (per-term correction bound -- kills the circularity)

For every l, ln(1 + 1/(3 x_l)) <= sum_{i < k} ln(1 + 1/(3 x_i)) =
E_k ln 2 = delta_nat (all terms positive). Exponentiating:
1/(3 x_l) <= e^{delta_nat} - 1 = tau, i.e. x_l >= 1/(3 tau) for
every l. This bounds every per-element correction with no prior
knowledge of x_min. The naive route bounds tau by x_min and x_min by
tau; taking the closure sum first breaks the loop -- manifestly so,
since tau = D / 3^k is a function of the rung integers alone, prior
to any orbit information. QED S5.

## S6 (element-sum bounds)

Write t_i = 1/(3 x_i), S = sum_i 1/x_i = 3 sum_i t_i. From
t - t^2/2 <= ln(1 + t) <= t for t >= 0 and
sum_i ln(1 + t_i) = delta_nat:

- lower: sum t_i >= sum ln(1 + t_i) = delta_nat;
- upper: sum t_i <= delta_nat + (1/2) sum t_i^2 <= delta_nat +
  (tau/2) sum t_i by S5, so (for tau < 2)
  sum t_i <= delta_nat / (1 - tau/2).

Hence 3 delta_nat <= S <= 3 delta_nat / (1 - tau/2). QED S6.

## S7 (grid-sum bounds)

By definition of u_i, 2^{-(u_i - u_0)} = x_0 / x_i, so
sum_i 2^{-(u_i - u_0)} = x_0 S. By (i) and the S2 bijection,

    sum_i 2^{-(u_i - u_0)} = sum_i 2^{-m_i/k - p_i}
      in [2^{-delta} G, 2^{delta} G],
    G = sum_{m=0}^{k-1} 2^{-m/k} = (1/2) / (1 - 2^{-1/k}).

With a = ln 2 / k and 1 - e^{-a} in [a (1 - a/2), a] (alternating
series, a > 0):

    k / (2 ln 2) <= G <= k / (2 ln 2) * 1 / (1 - ln 2 / (2k)).

QED S7.

## Assembly

**(iii):** x_0 = (x_0 S) / S = (sum_i 2^{-(u_i - u_0)}) / S. Apply
S7's enclosure to the numerator and S6's to the denominator:

    x_0 >= 2^{-delta} G / (3 delta_nat / (1 - tau/2))
        >= [k / (2 ln 2)] 2^{-delta} (1 - tau/2) / (3 delta_nat)
        =  x*/(2 ln 2) * 2^{-delta} (1 - tau/2),
    x_0 <= 2^{delta} G / (3 delta_nat)
        <= x*/(2 ln 2) * 2^{delta} / (1 - ln 2 / (2k)),

using x* = k / (3 delta_nat). The hypothesis tau < 2 is automatic:
delta < 1 gives tau = 2^delta - 1 < 1.

**(ii):** by (i), every u_i - u_0 = m_i/k + p_i >= 0 - delta and the
i = 0 element attains 0, so x_min in [x_0 2^{-delta}, x_0]. The
element with m_i = k - 1 (which exists by the S2 bijection) has
u_i - u_0 >= (k-1)/k - delta, and every element has
u_i - u_0 <= (k-1)/k + delta; so x_max in
[x_0 2^{(k-1)/k - delta}, x_0 2^{(k-1)/k + delta}]. The ratio
bounds follow by dividing the extreme cases (maximal exponent
spread (k-1)/k + delta - (-delta) = 1 - 1/k + 2 delta; minimal
spread (k-1)/k - delta - 0).

**(iv):** multiply the (ii) intervals by the (iii) interval.

**(v):** along the ladder delta <= |e_j| -> 0, hence tau -> 0 and
(with k -> infinity) every error factor in (iv) tends to 1.

**(vi):** immediate from the (iv) lower bound on x_min (first
bullet) and the (iii) upper bound on x_0 together with
x_min <= x_0 from (ii) (second bullet). QED.
