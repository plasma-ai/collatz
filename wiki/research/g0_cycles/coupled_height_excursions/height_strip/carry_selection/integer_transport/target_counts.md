---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/target_counts
desc: "Exact target-cycle lifts and finite controls; a small word-to-modulus ratio is not a source-conditioned probability."
tags: []
sources: []
created: 2026-10-27T19:43:41Z
updated: 2026-10-27T19:43:41Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/target_counts

***

The legal target count is an arithmetic count of height lifts of ordinary
cycles. It is not a collection of independent random residue tests. This
identity preserves the distinction between ordinary unit sources and
selected changed-forcing controls.

## Exact correspondence

Use the strip coordinates and numerator N(q) on the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/_index|integer-transport proof sketch]]. Let a positive rational unit source
have reduced denominator f. By [[theory/g0_cycles/L2691_modular_transport_conductor/_index|L2691's exact denominator split]],
f=f_D f_M with f_D=gcd(f,D), f_M=gcd(f,M), and D=f_D G.
For a legal periodic q put v_i=alpha_i+q_(i+1)-q_i. Telescoping prefixes gives

```text
N(q)=2^q_0*rho(v),
G|N(q)  iff  G|rho(v),
y_0=rho(v)/G,
y_(i+1)=(3*y_i+f_D)/2^v_i.
```

All y_i are positive odd integers when the divisor holds. To see integrality,
forward transport gives dyadic denominators from an integer start, whereas
each cyclic affine fixed-point formula gives a denominator dividing the odd
number D. Thus every phase is integral. Since v_i>=1, the successor
formula makes y_i odd by reducing its numerator equation modulo two.
The physical target at forcing f is R_i=f_M*2^q_i*y_i, and every literal
phase closes. This proves the full-phase assertion, not merely one residue.

Conversely let v be a positive word of length t and total a whose cycle at
forcing f_D is integral. Define d_0=0 and
 d_i=sum_(j<i)(v_j-alpha_j). Every height lift is q_i=q_0+d_i.
The seam holds because the two exponent totals agree. Its legal height
interval is exactly

```text
max_i(-d_i) <= q_0 <= min_i(H_i-d_i).
```

The number of lifts of that rooted word is therefore

```text
max(0, min_i(H_i-d_i)-max_i(-d_i)+1).
```

Positivity of the common source S and of the complementary forced recurrence
places every such target in the strict strip interior. Summing these lift
counts over the integral rooted words gives the exact target count. Repeated
physical words are allowed: target period may be a proper divisor of t.
Sources with the same f_D,t,a draw on the same underlying cycles.

## A rigorous count bound, without a probability conclusion

If T counts all legal periodic height words, then q is determined by q_0
and a positive composition v of a into t parts. Hence

```text
T <= (H_0+1)*binomial(a-1,t-1).
```

For a nontrivial ordinary unit source all odd physical phases are at least
three. Multiplying its 2t equations gives

```text
2^(2a)/3^(2t)=product_i(1+1/(3*x_i)),
a/t <= log_2(10/3),
tau_0=1/log_2(10/3) <= t/a < log 2/log 3.
```

Also H_0<=a-t since both half words have at least t positive exponents.
Binary entropy h decreases on [1/2,1], so with c=1-h(tau_0)>0
(approximately 0.01660578), the binomial bound gives T<=(a+1)2^((1-c)a).
For Lambda=a log 2-t log 3, [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published bound]] gives Lambda>=a^-13.3. Its source statement
is checked in the library, and its original proof is not reverified here.
Since 1-exp(-Lambda)>=a^-13.3/2, one obtains

```text
T/D <= 2*(a+1)*a^13.3*2^(-c*a).
```

This is a cardinality-to-modulus bound. It supplies neither a probability
space on hypothetical ordinary sources nor equidistribution conditional on
the two source divisibilities. It does not prohibit a correlated selection
of the zero residue. The value 0.05 for the exponential constant does not
follow from these premises.

## Finite controls and their scope

Ten retained sources with G>=10^6 have seventeen complete target height
words. The exact correspondence reconstructs nine primitive rotation classes:

| Forcing f_D | Primitive (period,total) | Classes |
| ---: | --- | ---: |
| 5 | (3,5) | 2 |
| 11 | (8,14) | 1 |
| 53 | (17,29) | 1 |
| 59 | (6,10) | 1 |
| 359 | (8,15) | 3 |
| 635 | (18,30) | 1 |

The forcing-359 targets in a (16,30) cell are repetitions of (8,15)
cycles. Complete target enumeration, every literal phase, the lift formula
and all conductor factors are checked from the retained source words.

Twenty-five retained full-U sources have empty actual-forcing target cells.
All have f_D=f>1. Twenty-three have normalized minimum below one. The other
two also fail leastness: at forcing 6511 the cycle 383->1915->383 has
exponents (2,5) and period two, below the source period 44; at forcing
2483=13*191, thirteen times the retained forcing-191 24-cycle is shorter
than the source period 50. These controls supply no counterexample to the
joint full-U, leastness and normalized-minimum-above-one relaxation, still
less to the complete ordinary-unit premise.

In a separate retained set of 135 full-U source words, counting changes
of sign of h after omitting its zeros differs in eleven cases from counting
changes of sign of U. The latter counts are 134 sources with one crossing
and one with three. The numbers of distinct consecutive-return types are
0,1,2,3,4,5 with frequencies 56,53,17,7,1,1. This distinguishes two
observables; no bound on the full return language follows.

All sets here are explicit finite inputs, not an exhaustive unbounded source
census or an independence model. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence entry point]]
reconstructs them and completes all twenty-five empty-cell joins. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/modular_transport|source-conditioned modular supplier]] and the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/return_envelopes|joint-return exclusion sketch]] retain their explicit open links.
