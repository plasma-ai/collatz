---
name: research/g0_cycles/binary_circuit_tower/filters_and_counts
title: Filters and counts of the binary circuit tower
desc: |
  For primitive guarded words in the circuits 110 and 10: the letters
  near a cut give a rational prediction of the phase, and either it is
  the phase or the denominator is exponentially large; an interval of
  odd-step counts holds few counts of guarded integer cycles. No
  disagreement of a prediction is shown and no count is excluded. No
  second reader has judged these arguments.
tags: []
sources: []
created: 2026-12-04T03:11:29Z
updated: 2026-12-04T03:11:29Z
---

# Filters and counts of the binary circuit tower

[[research/g0_cycles/binary_circuit_tower/_index|..]]

***

**This page reports a rational prediction of the phase at every cut
of a primitive guarded word, and a bound for the number of odd-step
counts of guarded integer cycles in an interval. The filters stop
because a prediction can be the true phase, and the counts exclude no
count.**
[[research/g0_cycles/binary_circuit_tower/_index|The index page has the alphabet, the coordinates, the notation and displays (1) to (3)]].

## Filters: a rational prediction of the phase at every cut

A **mask** is an integer vector `psi = (psi_0, ..., psi_N)`. At a cut
`p` its **state sum** is `V(psi) = sum over i of psi_i h_(p+i)`.

**Statement.** Let a primitive guarded word have its least phase at
the cut `p_0`. The constants `C` and `c` are absolute and are not
computed in the write-up.

- **(i)** From the cuts `p_0, ..., p_0 + 5L` and the first `L` letters
  in each direction from each of them, the table below forms `2L`
  integer rows and an integer `D >= 12^L`. Every mask orthogonal to
  all the rows has `D | q V(psi)`. For large `L` there are at least
  `(3 - alpha - o(1)) L` independent such masks with entries at most
  `2^L` in absolute value. If one of them has `V(psi) != 0`, then
  inequality (10) below holds.
- **(ii)** For `L >= C log(2n)` with `6L < m`, the letters at the
  positions from `-L` to `5L - 1` about the least cut give a rational
  number `hhat` such that either `h_0 = hhat` or inequality (11) below
  holds. Only the letters enter the computation of `hhat`.
- **(iii)** Put `L = floor(3m/20)`. For every large guarded word,
  either `q > 2^(m/10000)`, or every prediction made in this way at
  every cut `p`, from the letters at `-L` to `5L - 1` about `p`,
  equals the phase `h_p`. The window has at most `9m/10` letters.

The inequalities are

    q >= c (eta/(K L)) (6 (8/9)^5)^L,    (10)

    q >= c (eta/(K L)) (3/2)^L.    (11)

So on an integer cycle, for `L >= C log(2n)`, every mask of (i) with
entries at most `2^L` is an exact linear relation among the phases,
and the least phase equals every prediction of (ii).

**Argument for (i).** Fix a direction. For the cut `p_0 + i` and a
distance `j`, let `k_(i,j)` be the number of odd steps in the `j`
letters traversed, and put `lo_j = min over i of k_(i,j)` and
`hi_j = max over i of k_(i,j)`. Let the next letter traversed have
`o` odd steps and constant `c`, so `(o, c)` is `(2, 1)` for A and
`(1, 0)` for B. The table defines a multiple `Y_(i,j)` of the phase at
distance `j` from `p_0 + i`.

| Direction | Factor of the phase in `Y_(i,j)` | Numerator `num_j` | Divisor `div_j` | Forcing `E_(j,i)` |
| --- | --- | --- | --- | --- |
| Forward | `2^(k_(i,j) - lo_j) 3^(hi_j - k_(i,j))` | `3^(hi_(j+1) - hi_j)` | `2^(1 + lo_(j+1) - lo_j)` | `c 2^(k_(i,j) - lo_j) 3^(hi_(j+1) - k_(i,j+1))` |
| Backward | `3^(k_(i,j) - lo_j) 2^(hi_j - k_(i,j))` | `2^(1 + hi_(j+1) - hi_j)` | `3^(lo_(j+1) - lo_j)` | `-c 3^(k_(i,j) - lo_j) 2^(hi_(j+1) - k_(i,j+1))` |

Putting the letter map `2^(1+o) h' = 3^o h + c` into the table gives,
in both directions,

    div_j Y_(i,j+1) = num_j Y_(i,j) + E_(j,i).

The numbers `num_j` and `div_j` do not depend on `i`: this is what
the factors are chosen for. At `j = 0` the factor is 1, and every
`q Y_(i,j)` is an integer. Row `j` of a direction is the vector
`(E_(j,i))` over `i`. If a mask is orthogonal to the first `L` rows of
a direction, the sums `W_j = sum over i of psi_i Y_(i,j)` obey
`div_j W_(j+1) = num_j W_j` for `j < L`, and `num_j` is prime to
`div_j`, so the product of the `div_j` divides `q W_0`, which is
`q V(psi)`. The forward product is
`2^(L + lo_L)` and the backward product is `3^(lo_L)`, each with the
`lo_L` of its own direction. They are coprime, and `lo_L >= L` since
every letter has an odd step. So their product `D` is at least `12^L`
and divides `q V(psi)`.

For the number of masks: a nonzero forcing has `o = 2`, and then its
two exponents add up to at most `hi_j - lo_j <= j`, so
`|E_(j,i)| <= 3^j`; and the entries of one row have one sign. Map the
box of the masks with entries from 0 to `2^L` through the `2L` rows.
The number of values is at most the product over `j < L` of
`(1 + (5L + 1) 2^L 3^j)^2`, so some value is taken at least
`2^((3 - alpha) L^2 - C L log L)` times. The differences from one
mask of that fibre are orthogonal to all the rows and have entries at
most `2^L` in absolute value. If they span a space of dimension `r_0`,
there are at most `(2^(L+1) + 1)^(r_0)` of them, which gives the
count.

For (10): by (1), `h_(p_0+i) <= 2^eta (9/8)^i h_0` and
`h_0 < K/(18 Lambda)`, so `|V(psi)| <= C L (K/eta) (2 (9/8)^5)^L`. If
`V(psi) != 0`, then `q |V(psi)| >= D >= 12^L`.

**Argument for (ii).** Use the cuts 0 to `N = 4L` from the least cut.
The box argument gives a nonzero mask `psi` orthogonal to the `2L`
rows, with entries at most `2^L`. Let `mu_i` be the product of the
multipliers `9/8` and `3/4` from the least cut to cut `i`, also for
negative `i` along the repeated word. Write

    h_(p_0+i) = mu_i (h_0 + omega_i),    omega_0 = 0,    omega_(i+1) - omega_i = eps_i = c_i/(3^(o_i) mu_i),

with `(o_i, c_i)` the data of letter `i`. Put
`Psi(Z) = sum over i of psi_i mu_i Z^i`, and write `[Psi]_i` for its
coefficient at `Z^i`. Cancelling the clocks in the table shows that,
up to a nonzero factor for each row, the forward row `j` is
`(mu_i eps_(i+j))` and the backward row `j` is `(mu_i eps_(i-j-1))`.
So the orthogonality reads

    sum over i of [Psi]_i eps_(i+j) = 0    for -L <= j <= L - 1.    (12)

The state sum of the mask is
`V = Psi(1) h_0 + sum over i of [Psi]_i omega_i`. If `Psi(1) != 0`,
this determines a candidate for `h_0`. If `Psi(1) = 0`, divide by
`Z - 1` as follows.

Let `Psi_s = Psi/(Z - 1)^s`, with coefficients `p_i`. Suppose that the
numbers `p_i/mu_i` are integers, that (12) holds for `Psi_s` at the
shifts from `-L` to `L + s - 1`, and that `Psi_s(1) = 0`. Put
`V_s = sum over i of (p_i/mu_i) h_(p_0+i)`.

- The coefficient of `Psi_(s+1)` at `Z^i` is the number
  `-(p_0 + ... + p_i)`, which is also `p_(i+1) + p_(i+2) + ...`.
  Divided by `mu_i`, the first form has only powers of 3 in its
  denominators and the second only powers of 2. So the new
  coefficients divided by `mu_i` are integers again.
- `V_s` is an integer. Each `h_(p_0+i)` is `mu_i h_0` plus a number
  whose denominator is a power of 2, and the coefficient of `h_0` in
  `V_s` is `Psi_s(1) = 0`. So the denominator of `V_s` is a power of
  2. Also `q V_s` is an integer and `q` is odd.
- By (i), used with `L + s` forward letters and `L` backward letters,
  an integer `D_s >= 12^L 4^s` divides `q V_s`. It divides `V_s`,
  because `q` is prime to 6.
- `V_s` is small. Write `|.|_1` for the sum of the absolute values
  of the coefficients. Expanding `(1 - Z)^(-s)` gives the bound
  `|Psi_s|_1 <= binomial(N, s) |Psi|_1`, and the binomial theorem
  gives `binomial(N, s)/4^s <= (5/4)^N`. The mask has
  `|Psi|_1 <= (N + 1) 2^L (9/8)^N`, and (1) gives the bound
  `|V_s| <= 2^eta h_0 |Psi_s|_1`. So `D_s/|V_s|` is at least
  `c (eta/(K L)) (6 (32/45)^4)^L`, and `6 (32/45)^4 >= 3/2` because
  `4 * 32^4 > 45^4`. By Rhin's inequality this ratio exceeds 1 when
  `L >= C log(2n)`. So `V_s = 0`.
- Let `Q_i` be the coefficients of `Psi_(s+1)`. The sum
  `sum over i of Q_i eps_(i+j)` is constant for `-L <= j <= L + s`,
  because its successive differences are the sums (12) for `Psi_s`.
  At `j = 0` it equals `sum over i of p_i omega_i = V_s = 0`, by
  summation by parts. So (12) holds for `Psi_(s+1)` at the shifts from
  `-L` to `L + s`.

The degree drops by one at each division, so the last letter used
stays at most `N + L - 1`. As `Psi` is not zero, the divisions end at
some `s` with `Psi_s(1) != 0`. Put

    hhat = -(sum over i of p_i omega_i)/Psi_s(1).

Then `V_s = Psi_s(1) (h_0 - hhat)`. If it is not zero,
`q |V_s| >= D_s`, and the ratio above is (11).

**Argument for (iii).** At any cut `p`, take `L = floor(3m/20)`,
`N = 4L`, and masks with entries at most `(7/4)^L`. The box argument
still gives a nonzero mask, because `49/16 > 3`. The correction over a
prefix of at most one lap is at most `2^eta` from any cut, so
`|V_s| <= 2^eta h_p |Psi_s|_1`, and the ratio of `D_s` to this bound
is at least `c beta_0^L/(L h_p)` with `beta_0 = (48/7)(32/45)^4`. By
(1), `h_p <= 2^eta (9/8)^a h_0`. The guard gives `a/m < 5/7`, because
`3^12 > 2^19`, and Rhin's inequality gives `h_0 <= C m^(14.3)`. The
write-up reports the integer comparison
`(beta_0^21/(9/8)^100)^64 > 2`, which gives
`beta_0^(3m/20)/(9/8)^(5m/7) > 2^(m/8960)`. This absorbs the powers of
`m`, so the ratio exceeds `2^(m/10000)` for large `m`, at every cut.
The divisions by `Z - 1` go through as in (ii).

**Standing.** *Report, not derived here.* No second reader has judged
this argument. The second reader of the valleys and the cut count
read the statement and parts of the argument, and says that it did
not examine the argument. Its one outside statement is Rhin's inequality, which
is explicit; the constants `C` and `c` and the size from which (iii)
holds are not computed. The write-up reports replays of the two
recurrences on all 224 guarded mixed rooted words of at most 11
letters and sample computations at `(K, n, m) = (306, 485, 179)` and
on one word of 47 letters; no rerun is on file.

**What it does not give.** No disagreement between a prediction and
the phase is shown for any word. A mask can be an exact identity of
the letters. On the grouped word `A^a B^b`, inside the run of letters
A, `8 h_(i+1) - 9 h_i = 1`, so the mask `(9, -17, 8)` has state sum 0
for every starting value, and its translates give more independent
masks with state sum 0 than the box argument promises. After the
divisions the coefficient of `h_0` is never zero, but the prediction
can be the true phase. That is what an integer cycle requires.

## Counts: few odd-step counts carry a cycle

**Statement.** With the `d`, `theta` and `c_p` of [[research/g0_cycles/binary_circuit_tower/valleys_and_cut_count|the page of the valleys and the cut count, which defines them]], put `nu = d/(d + theta)`, which is `0.3371065...`, and
`delta_U = ln 5/ln 16384`, which is `0.1658520...`. The constants
depend on `eps` and are not made explicit.

- **(i)** For `0 < tau < 1/4`, at most `C tau^(-nu)` guarded integer
  cycles in this alphabet have `eta >= tau`.
- **(ii)** Put `chi_1 = kappa nu/(1 + kappa nu)`, which is
  `0.5811752...`. For every `eps > 0` and `R >= 2`, an interval of
  length `R` contains at most `C(eps) R^(chi_1 + eps)` odd-step
  counts `K` of guarded integer cycles in this alphabet.
- **(iii)** Put `chi_2 = kappa delta_U/(1 + kappa delta_U)`, which is
  `0.4057161...`. For the single switched excursion, there is a list
  of at most `C(eps) R^(chi_2 + eps)` count pairs `(s, t)` that
  contains every guarded pair with `K` in the interval and an
  integral lap. The list is found by decoding a number of blocks of
  the order of `log R` at each end.

**Argument for (i).** Take `q = 1`. The least phases in `[Y, 2Y)` are
counted as the low cuts were: stop the future of each at
`T_0 = ceil(log2(2Y))`; the stopped string ends at a phase that is at
least the start, so its height is at least `-1`; and a stopped string
holds at most one such integer. So at most `C X^d` cycles have least
phase below `X`. By part (iv) of the cut count on that page, the cycles with least
phase at least `X` have margins summing to at most `C X^(-theta)`, so
at most `C/(tau X^theta)` of them have `eta >= tau`. Take
`X = tau^(-1/(d + theta))`.

**Argument for (ii).** Let two counts `K < K'` in the interval carry
cycles with margins below `tau`. The guard fixes `n` and `n'`, and the
margins differ by `l - j alpha` with `j = K' - K` and an integer `l`.
For each `kappa' > kappa`, the theorem of Wu and Wang, with constant
coefficient 0, gives `|l - j alpha| >= c(kappa') j^(-kappa')`; the
finitely many `j` below its threshold are covered by the
irrationality of `alpha`. So `j >= c tau^(-1/kappa')`, and at most
`C (1 + R tau^(1/kappa'))` counts in the interval carry a cycle with
margin below `tau`. Add (i) and take
`tau = R^(-1/(nu + 1/kappa'))`.

**Argument for (iii).** Fix `0 < rho_0 < 1/8`. Keep every guarded pair
with `1 - lambda < rho_0`; as in (ii) there are at most
`C (1 + R rho_0^(1/kappa'))` of them. For the other pairs, (3) puts
the integer at the designated cut in `0 < h < 4/rho_0`. Take
`j_0 = ceil(log_16384(4/rho_0))`. Each of the `5^(j_0)` strings of
`j_0` climb orientations fixes `h` modulo `16384^(j_0)`, so it has at
most one integer in the range: at most `C rho_0^(-delta_U)`
candidates. From a candidate `h`, decode `j` climb blocks forward to
`f` and `l` pairs backward to `g`, and put `A_0 = f/u^j` and
`B_0 = g/w^l`. If the two full paths meet at the crest, then

    (B_0 - (4/5) w^(-l))/(A_0 + C_U u^(-j)) <= lambda <= B_0/A_0.    (13)

Indeed the forward end divided by `u^s` lies between `A_0` and
`A_0 + C_U u^(-j)`, the backward end divided by `w^t` lies between
`B_0 - (4/5) w^(-l)` and `B_0`, and the two ends are equal. The
interval (13) has length at most `((4/5) w^(-l) + C_U u^(-j))/h`,
because `A_0 >= h >= B_0`. By Rhin's inequality at heights up to
`2R + 1`, two guarded values of `lambda` with `K` in the interval
differ by at least `c (2R + 1)^(-13.3)`. So `j` and `l` of the order
of `log(2R)` make (13) shorter than that, and then each candidate
keeps at most one pair, since `K` and `n` determine `s` and `t`. The
pairs with too few blocks for the test are of the order of
`j_0 + j + l` in number and are kept. Take `rho_0` of the order of
`R^(-1/(delta_U + 1/kappa'))`.

An earlier write-up has (13) and a weaker use of it: among the
multiples `(d s_0, d t_0)` of a good upper convergent `t_0/s_0` of
`ln u/ln w`, with `d` in a stated range, all but a vanishing
proportion of the pairs have no integral order.

**Standing.** *Report, not derived here.* No second reader has judged
these arguments. The second reader of the cut count checked the count
of least phases that (i) uses, with the constant
`2^(4d + c_p)/(1 - 2^(-d))` in the place of `C`, and read the rest
without examining the spacing of the counts or the outside theorem.
The arguments use the theorem of Wu and Wang, whose threshold
is effectively computable and not stated, so the constants are not
explicit; part (iii) also uses Rhin's inequality. The write-up reports
one run of the list: for `2900 <= K <= 3400` and `rho_0 = 2^(-16)`
there are 42 guarded pairs and the list is empty. No rerun is on file.
For all cycles, not only this alphabet,
[[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|L13497 (tier 0) bounds the odd-step counts in an interval of length `H` by a multiple of `H^(133/143)`]],
from the collective margin of L13496. The margin count used here is
special to this alphabet.

**What it does not give.** A pair kept by the list can still hold one
integral lap. No count is excluded by (ii).
