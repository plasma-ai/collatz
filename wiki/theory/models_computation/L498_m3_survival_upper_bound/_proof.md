---
name: theory/models_computation/L498_m3_survival_upper_bound/_proof
desc: |
  Proof of L498: endpoint relaxation of the survival condition to
  the single constraint a_k >= nu3(k), the rational tilt bound on
  binomial tails at t = 41/24, the Beatty floor
  65 nu3(k) >= 41k + 1 from 3^41 < 2^65, and the assembly into
  N3(k)^65 <= R^k with the isolating interval for R^(1/65).
tags: []
sources: []
created: 2026-07-23T16:40:00Z
updated: 2026-10-31T20:25:08Z
---

# theory/models_computation/L498_m3_survival_upper_bound/_proof

[[theory/models_computation/L498_m3_survival_upper_bound/_index|..]]

***

Notation as in the statement: survivor words, N3(k), and
nu3(k) = least a >= 0 with 3^a > 2^k are L47's objects at m = 3;
R = 65^65 / (24^24 * 41^41).

**Step 1 (endpoint relaxation).** A survivor word of length k
satisfies 3^{a_i} > 2^i for every i <= k; in particular at the
endpoint i = k, so a_k >= nu3(k). Dropping every prefix constraint
and keeping only the endpoint constraint over-counts: the number of
words v in {0,1}^k with a_k >= nu3(k) is exactly the binomial tail
sum over a >= nu3(k) of C(k, a). Hence
N3(k) <= sum_{a >= nu3(k)} C(k, a), which is (a).

**Step 2 (rational tilt).** For any rational t >= 1 and any integer
A >= 0, expanding (1 + t)^k by the binomial theorem and using
positivity of every term plus t^a >= t^A for a >= A gives
(1 + t)^k >= sum_{a >= A} C(k, a) t^a >= t^A sum_{a >= A} C(k, a),
hence sum_{a >= A} C(k, a) <= (1 + t)^k / t^A. Every quantity is a
positive rational.

**Step 3 (Beatty floor).** 3^a > 2^k iff a > k log_3 2, and
3^a = 2^k is impossible for (a, k) != (0, 0) by unique
factorization, so nu3(k) = floor(k log_3 2) + 1 > k log_3 2. The
integer inequality

    I1:  3^41 < 2^65

says exactly 41/65 < log_3 2. Therefore
65 nu3(k) > 65 k log_3 2 > 41 k, and since both outer quantities
are integers,

    65 nu3(k) >= 41 k + 1   for every k >= 1.

**Step 4 (assembly).** Apply Steps 1-2 with A = nu3(k) and
t = 41/24. (This t is the exact minimizer of (1 + t) / t^{41/65}
over t > 0; only t >= 1 is needed for validity.) Raising to the
65th power and using Step 3 together with t > 1:

    N3(k)^65 <= (1 + t)^{65 k} / t^{65 nu3(k)}
             <= (65/24)^{65 k} / (41/24)^{41 k + 1}
             <  ((65/24)^65 / (41/24)^41)^k.

The base simplifies exactly:
(65/24)^65 / (41/24)^41 = 65^65 / (24^{65 - 41} * 41^41) = R. This
is (b); every inequality in the chain is between explicit positive
rationals.

**Step 5 (gap versus 2, and isolation).** The claim's (c) is the
integer inequality

    I2:  65^65 < 2^65 * 24^24 * 41^41,

verified by exact big-integer comparison. With r3 the unique
positive real 65th root of R, (b) gives N3(k) <= R^{k/65} = r3^k.
The isolating interval is two further exact big-integer
comparisons, cleared of denominators: (19319/10000)^65 < R iff
19319^65 * 24^24 * 41^41 < 65^65 * 10000^65, and
R < (1932/1000)^65 iff 65^65 * 1000^65 < 1932^65 * 24^24 * 41^41
(the evidence carries out both cross-multiplications).
Finally N3(k)/2^k <= (r3/2)^k and r3/2 < 966/1000 by the upper
endpoint. QED.

**Why this route.** The per-k mechanism of Steps 1-3 covers all k
simultaneously: the only inputs are the two integer inequalities I1
and I2 and the binomial theorem, so no finite verification
masquerades as a uniform claim. The finite per-k rows in the
evidence (N3(k) against the tail and against R^{k/65} at small k)
are consistency data feeding nothing.

**Where the slack lives.** Step 1 discards every prefix constraint
of the survival condition: the relaxation counts words that dip at
some intermediate level and recover by the endpoint. Step 2's tilt
t = 41/24 is the exact minimizer for the exponent 41/65 that Step 3
supplies. Step 3 costs the rational approximation 41/65 < log_3 2 as
well as the integrality rounding. Running Steps 1-5 at a closer
rational p/q < log_3 2 with 3^p < 2^q, such as the convergent
306/485, lowers the rate bound to 2^{H(p/q)}, H the binary entropy.
That bound decreases toward the entropy floor 2^{H(log_3 2)} and
never passes it, because the endpoint-relaxed count has that rate.
Only a bound below that floor must re-consume prefix structure --
see the tighten_the_relaxation door.
