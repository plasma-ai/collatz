---
name: theory/g1_tower/L3533_ramp_packet_merging_barrier/_proof
desc: "Exact signed separation, ternary span accounting, and finite positive-integer realization of the ramp merging obstruction."
tags: []
sources: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T20:40:00Z
---

# theory/g1_tower/L3533_ramp_packet_merging_barrier/_proof

***

## Actual integer realization

For an odd anchor x+1=2^d M, consecutive shortcut resets satisfy
2^(g+d') M'=3^d M+2^g-1. A prefix has
2^K M_r=3^D M_0+A, with recurrence

```
(D,K,A) -> (D+d,K+g+d',3^d A+2^K(2^g-1)).            (1)
```

For depths 2,3,...,r+2 and gaps one, (1) gives D_r and K_r in the
statement. Put h=r+2, a_r=D_r+h and C_r=3^h A+2^K_r.
The displayed identity at r=4 is checked by integer arithmetic. Adding
the next reset replaces C_r by 3^(r+3) C_r+2^K_(r+1).
Induction therefore gives exactly the atom list in the statement.

C_r is odd and prime to 3. Since 2 generates the units modulo 3^a_r,
there are arbitrarily large N with 2^N=C_r modulo 3^a_r. For such N,

```
M_0=(2^N-C_r)/3^a_r
```

is a positive odd integer. For every prefix (D_j,K_j,A_j), set

```
C_j=(C_r-3^(a_r-D_j)*A_j)/2^K_j,
M_j=(2^(N-K_j)-C_j)/3^(a_r-D_j).
```

The remaining-tail formula from (1) makes C_j odd and integral, and
the congruence for N makes M_j integral. Taking N sufficiently large
makes all M_j positive. Formula (1) then gives the exact resets and
their prescribed depths, because M_j and M_(j+1) are odd. The same
large N makes the marked bank exceed the sum of the absolute atom
values. Thus no bank-containing subsum is zero. Each r has one
ordinary finite integer realization; changing r generally changes that
integer and is not an infinite H1 orbit.

## Signed separation

The atoms have strictly increasing dyadic exponents and strictly
decreasing ternary exponents. In every nonempty subset, the term of
least dyadic exponent and the term of least ternary exponent are
unique. Its sum therefore has exactly those two valuations.

Divide the atom list by 3^H_r. The negative atom has absolute value
B=280*3^6. The first positive atom is 17*3^16>2B. The next two
positive values, when present, are

```
t_4=2^22>3B/2,
t_5=2^30/3^7>3B/2.
```

The later values are t_j=2^K_j/3^H_j. For j>=6,

```
t_(j+1)/t_j = 2^(j+4)/3^(j+3) <= q=2^10/3^9<1,
sum_(j>=6) t_j <= (2^39/3^15)/(1-q)<B/2.              (2)
```

All inequalities are exact rational comparisons. A subset containing
the first positive atom has magnitude at least half that atom. If its
first atom is the negative one, either it contains t_4 or t_5 and its
positive contribution exceeds 3B/2, or it contains only the tail,
whose entire sum is less than B/2. Otherwise the subset is positive.
Every subset thus has magnitude at least half its first atom's
magnitude. Only the subset containing the negative atom needs this
factor of one half. In particular, all nonempty subset sums are nonzero.

## Every partition pays its ternary spans

Normalize a group sum as c*2^u*3^v. Its valuations are the extreme
clocks just identified. If its first and last ternary exponents are
v_first and v_last, its coefficient has absolute value at least
3^(v_first-v_last), except possibly for the group containing the
negative atom, which has half that lower bound. Consequently

```
2P >= 3^S,
S=sum_groups(v_first-v_last).                        (3)
```

For ell groups, S is at least the total ternary range minus the ell-1
largest consecutive gaps. Indeed the union of ell span intervals has
at most ell components. Its complement has at most ell-1 gaps, each
between consecutive atoms; overlap only increases the sum of spans.
The range is a_r-4=D_r+r-2. The consecutive gaps are
10,6,7,8,...,r+2, each at most r+2 when r>=8. Thus ell<=k implies

```
S >= D_r+r-2-(k-1)(r+2)=D_r+(2-k)r-2k.
```

Taking logarithms in (3) proves the coefficient bound. For k<=3 and
r>=9, removing the two largest gaps gives the sharper
2P>=3^(D_r-r-5).

The marked bank coefficient remains one. All merged ternary clocks
stay below a_r, so the envelope is still a_r. Relative to the terminal
pole's quality L-kappa*(r+2), with N=L+K_r, the gain is

```
K_r-kappa*D_r-lambda*log2(P)
 <= (1-kappa-lambda*alpha)D_r
    +[2+lambda*alpha*(k-2)]r+2*lambda*alpha*k+lambda,
alpha=log2(3).                                      (4)
```

For fixed k,lambda>1,kappa>0, the coefficient of the quadratic D_r
is negative. Equation (4) is eventually negative uniformly over every
partition. A sequence of merges without splitting produces such a
partition; even arbitrary re-partitioning is already allowed. Fresh
signed identities, splitting, bank changes and modular wrapping are
not subject to (3) and are not excluded.
