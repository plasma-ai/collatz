# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd), fix an
integer d >= 7, put a = floor(d log2 3) - 2, G = a - d and
M = 2^(d-6), and let b_0, ..., b_(M-1) in {0, 1} be a plateau word,
with s_i = b_0 + ... + b_(i-1). Fix rho in [0, 1], put
e_i = s_i - rho i, let Delta >= max e_i - min e_i over 0 <= i <= M,
and put g = d log2(3) - a - rho and
ht(m) = 1 + (m/2) log2 m + (m+1) Delta (with 0 log2 0 = 0). Fix an
integer B. For 0 <= j < M and integers m >= 1 let A(j, m) be the
inequality
d log2(3) m > B + g (j + 2m + 1) + Delta + ht(m) + 1/50.
Let beta_j be the least integer m0 >= 1 such that A(j, m) holds for
every integer m with m0 <= m <= (M - j - 1)/2, and call j admissible
when beta_j <= (M - j - 5)/2. Suppose that 0 is admissible, let J be
the largest j such that 0, 1, ..., j are all admissible, and put
p = J + floor((M - J)/2). If
B - 1 + g p - Delta
    >= 2 + beta_0 d log2(3) + (beta_0/2) log2(beta_0) + beta_0 Delta,
then no integer y with 2^(B-1) <= y < 2^B has a T-orbit that begins
with the parity word 1^d 0^(G+b_0) 1^d 0^(G+b_1) ... 1^d 0^(G+b_(M-1)).
[map: T]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x. Fix an integer `d >= 7` and put

    a = floor(d log2 3) - 2,    G = a - d,    M = 2^(d-6).

A **plateau** is a run of M blocks `1^d 0^(G + b_i)`, `b_i` in {0, 1}:
the plateau of depth d in the logarithmic-depth family has exactly this
form. Let `s_i = b_0 + ... + b_(i-1)`. Fix a slope `rho` in [0, 1], put
`e_i = s_i - rho i`, let `Delta` be at least the **spread**
`max e_i - min e_i` over `0 <= i <= M`, and put

    g = d log2(3) - a - rho,    ht(m) = 1 + (m/2) log2 m + (m+1) Delta,

with `0 log2 0 = 0`. The number g is the growth of `log2` of the orbit
per block, up to the spread. Fix an integer B, the entering height in
bits. For `0 <= j < M` and integers `m >= 1` let `A(j, m)` be the
inequality

    d log2(3) m > B + g (j + 2m + 1) + Delta + ht(m) + 1/50.

Let `beta_j` be the least integer `m0 >= 1` such that `A(j, m)` holds
for every integer m with `m0 <= m <= (M - j - 1)/2`, and call j
**admissible** when `beta_j <= (M - j - 5)/2`. Suppose that 0 is
admissible, let J be the largest j such that `0, 1, ..., j` are all
admissible, and put `p = J + floor((M - J)/2)`.

**Claim.** If

    (F)    B - 1 + g p - Delta
               >= 2 + beta_0 d log2(3) + (beta_0/2) log2(beta_0) +
                  beta_0 Delta,

then no integer y with `2^(B-1) <= y < 2^B` has a T-orbit that begins
with the parity word `1^d 0^(G+b_0) 1^d 0^(G+b_1) ... 1^d 0^(G+b_(M-1))`.

The hypotheses involve the word only through `rho` and `Delta`; there
is no condition on its convergents, on its periodic structure or on the
nonvanishing of any form. For `B >= 0`, since `ht(m) > (m+1) Delta`,
`A(j, m)` needs `Delta < d log2 3`.

**The two thresholds.** The definition of `beta_j` asks for `A(j, m)` at
every degree from `beta_j` up to `(M - j - 1)/2`, and J asks for an
unbroken run of admissible windows from window 0. The proof uses both:
its case analysis needs the inequality at two different degrees above
the threshold, and its coherence step needs two consecutive admissible
windows. The simpler definitions, the least m at which `A(j, m)` holds
and the largest admissible j, would need `A(j, m)` to be monotone in m,
which is not true for every spread. When
`Delta <= (log2 3 - 1/2) d - 4` it is monotone, and then the two pairs
of definitions agree ([proof](_proof.md), Section 6).

**Size of the condition.** For `rho = 1/2` and `Delta = 1`, which cover
every word in `{01,10}^*`, the table gives the largest `B_max` such that
the hypotheses hold at every integer B from 9 to `B_max`; they fail at
`B_max + 1`. A plateau is entered at no fewer than 9 bits once
`d >= 9`, so no integer below `2^(B_max)` follows any such plateau word.
The last two rows give `B_max / M` and `B_max / (g M)` to two decimals,
so they are approximate.

| d | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 |
| `B_max` | 90 | 221 | 470 | 1041 | 2057 | 4442 | 8647 | 15991 | 36130 |
| `B_max/M` | 1.41 | 1.73 | 1.84 | 2.03 | 2.01 | 2.17 | 2.11 | 1.95 | 2.21 |
| `B_max/(gM)` | 0.93 | 0.82 | 1.09 | 0.89 | 1.08 | 0.89 | 1.04 | 1.21 | 1.00 |

With `Delta = 4` and the same slope, `B_max` is below `g M` at every
depth from 14 to 20. With `Delta = M/4`, which is the spread of the
word `1^(M/2) 0^(M/2)` at its best slope 1/2, `A(0, m)` fails at
`m = floor((M-5)/2)` already for `B = 9`, so window 0 is not admissible
for any `B >= 9`, at every depth from 12 to 60.

**A computed consequence for seeds of two sizes.** Consider the members
of the logarithmic-depth family of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]]
whose plateau words at depths 7 to d all lie in `{01,10}^*`. No positive
integer of exactly 1000 bits follows such a member through its plateau
of depth d, for

    d = 20, 22, 25 to 30, 32 to 35, 37 to 42, 44 to 47, 49 to 52, 54 to 59,

and no positive integer of exactly `10^6` bits does, for

    d = 27, 29, 32 to 35, 37 to 42, 44 to 47, 49 to 52, 54 to 59.

The [proof](_proof.md), Section 7, bounds the entering height that such
a seed can have at plateau d, and the evidence checks the hypotheses at
every integer B in that range. These are the only seed sizes and depths
covered.
