---
name: theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity/_proof
desc: "Explicit minimum-to-maximum growth and integer spacing on a shared arc, with separate finite and infinite logarithm ranges."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity/_proof

***

Let m and X be the minimum and maximum of a cycle presented with K
phases. Each row has e>=1 and satisfies

    x_next+1 <= (3/2)(x+1).

Every state is reached from a minimum in at most K-1 rows, including
in a repeated presentation. Therefore

    X+1 <= (3/2)^(K-1)(m+1).                      (1)

For a nontrivial ordinary cycle, the
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_proof|finite
and global estimates in L2921]] give

    m+1 < 2^35 K^2                  if K<2^65536,
    m+1 < 2^18433 K^6               for every K.  (2)

For the first inequality, n=2K-A satisfies 1<=n<K, and
Lambda>2^-35/n together with Lambda<K/(3m) gives
m<2^35 K^2/3. The second follows from
m<(2^18433/3)K^(17/3). In each case the displayed slack absorbs
the added one. The trivial odd cycle m=X=1 satisfies (2) directly.

The exact rational comparisons

    sqrt(3)/2 < 7/8,    (7/8)^8 < 1/2

imply (sqrt(3)/2)^K<2^-floor(K/8). For K>=512,

    K^2 < 2^(floor(K/8)-36).                      (3)

To prove (3), on the first eight-integer block use
519^2<2^28. At each subsequent block its worst-case left side
increases by at most (527/519)^2<2, whereas the right side doubles.
For K>=2^18 the same induction, starting at that block, gives

    K^6 < 2^(floor(K/8)-18434).                    (4)

The base is (2^18+7)^6<2^(32768-18434), and all subsequent
sixth-power block ratios are bounded by (136/128)^6<2.

Divide the right side of (1) by 3^(K/2-1). The ratio is

    2*(sqrt(3)/2)^K*(m+1).

For 512<=K<2^65536, use the first of (2) and (3) to make this
strictly less than one. For K>=2^65536, use the second of (2) and
(4). This proves X<3^(K/2-1) without an unstated asymptotic threshold.

Suppose now two aligned ordinary cycles share an arc of L letters,
with total E on that arc. Subtracting their two literal compositions gives

    2^E(y_end-x_end)=3^L(y_start-x_start).

Because the four states are integers and gcd(2,3)=1, the endpoint
difference is a multiple of 3^L. If both maxima are below 3^L, its
absolute value is smaller than 3^L, and so it vanishes. Equal endpoints
have the same deterministic forward orbit and exact valuations; following
K rows recovers every aligned state and letter.

When at most two letters differ on a circular K-letter word, a common
arc has length at least (K-2)/2. For K>=512 the proved maximum bound
is strictly below 3^L. The words must therefore coincide. The argument
never assumes equal division totals or primitive presentations.

Ordinary integer spacing is essential: rational endpoint differences
can be nonzero multiples of 3^L divided by their conductor. For positive
3x-1 cycles the logarithmic defect is negative, outside L2921; multiplier
five has log5 in place of log3. Their actual sparse comparisons are not
excluded. No bound on K and no proof of L526 follows from this obstruction.
