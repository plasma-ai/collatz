---
name: theory/models_computation/annular_gluing/L12832_native_repeat_clock/_proof
title: "Native repeat delay and finite complexity clocks"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Native repeat delay and finite complexity clocks

***

## Equal factors and one actual source

Iterating the recurrence over an equal factor of length h and subtracting
the two occurrences gives

```text
Q^h (y_(s_prime+h)-y_(s+h)) = P^h (y_(s_prime)-y_s).
```

Coprimality proves both divisibilities. Positivity and P>Q imply strict
growth of the y_i. Also y_(i+1)+1<=lambda(y_i+1), because R e_i+Q<=P.
Therefore

```text
0 < y_(s_prime)-y_s < (y+1)lambda^s_prime.
```

The positive integer difference is at least Q^h. This proves the strict
cleared bound. All states belong to one original; two independently
chosen realizations of the factors cannot be subtracted in this way.

## Finite complexity clock

When L>=h+a, the factors starting at 0,...,a are all defined. If there
are at most a distinct factors, two repeat at s<s_prime<=a. The preceding
bound and lambda>1 give y+1>Q^h/lambda^a. Taking a=h+1 gives the stated
cleared inequality.

For a general bound p_w(h)<=floor(alpha h+beta), alpha>=0, beta>=0,
put gamma=log_2(Q)-alpha log_2(lambda). When the length condition holds,

```text
log_2(y+1) > gamma h-beta log_2(lambda).
```

If h=floor((L-beta)/(alpha+1))>=1 and the complexity bound holds there,
the length condition follows and the right side is greater than
gamma L/(alpha+1)-gamma(beta/(alpha+1)+1)-beta log_2(lambda) when gamma>0.
This supplies a positive clock rate only on that restricted class.

For the three displayed ratios, lambda<2 and Q^2/P>4. Hence the bound
at a=h+1 gives log_2(y+1)>2h-1>=L-3, sufficient for L>=6. For 243/128,
Q^2/P>64 gives log_2(y+1)>6h-1>=3L-7, sufficient for L>=4. For
2187/2048, Q^2/P>1024 gives log_2(y+1)>10h-1, sufficient for L>=3.

For an infinite word, repeat among the first p(h)+1 factors. The same
inequality gives p(h)>(h log Q-log(y+1))/log(lambda). Dividing by h
proves the liminf bound. It does not impose low complexity on a
hypothetical counterexample; high-complexity words remain possible.

## Controls and verification

The 3x-1 control coordinates 0 and -1 are constant and fail positive
strict growth. The native 5x+1 laps have P/Q=125/128<1. Neither control
satisfies this proposition's hypotheses. Its proof uses integer states
of one positive original, rather than rational or 2-adic shadows.
The finite evidence checks exact repeats, source clocks, and literal
native ceiling transitions. The proof is author-recorded and has no
external source premise.
