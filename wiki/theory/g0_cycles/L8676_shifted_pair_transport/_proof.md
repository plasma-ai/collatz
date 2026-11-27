---
name: theory/g0_cycles/L8676_shifted_pair_transport/_proof
desc: "Exact shifted-pair transport forces two crossing directions at balanced shifts; every multi-lap instance is an old shift."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8676_shifted_pair_transport/_proof

Subtract the two actual successor rows after multiplying the row at $i$
by $2^{\tau_i}$. The exponent identity
$\tau_{i+1}=\tau_i+e_i-e_{i+s}$ gives

$$3z_i+2^{\tau_i}-1=2^{e_{i+s}}z_{i+1}.$$

For $\tau_i>0$, $z_i$ is an odd integer. For $\tau_i<0$,
$2^{-\tau_i}z_i$ is an odd integer. At $\tau_i=0$ it is the
difference of distinct values. Thus it cannot vanish. At a negative
to positive crossing the forcing must be positive, so $\tau_i>0$;
the displayed row gives $3w<2^{\tau_i}-1$. Since $w\ge1$, this
requires $\tau_i\ge3$. Multiply by $2^{-\tau_i}$ at the opposite
crossing to obtain the other assertion.

Summing gives $\sum_i\tau_i=Kc'-sE$. If all $z_i$ were positive,
multiplying $2^{\tau_i}x_i>x_{i+s}$ would give
$2^{\sum\tau_i}>1$. All negative gives the reverse inequality.
When the sum is zero neither is possible. Cyclicity and nonvanishing
then give both crossing directions. Finally
$S_{i+s+qK}=S_{i+s}+qE$ proves the exact multi-lap identity.

In particular, if $g=\gcd(K,E)>1$, put $k=K/g,e=E/g$.
For every $1\le j<g$ use $s=jk,c'=je$. At least one such window
has sum at most $je-3$ and another has sum at least $je+3$.
If either side of this necessary excursion is missing, the word
cannot be a distinct ordinary integer unit cycle. This applies
without a common-odd-part assumption on any grouped forcing.

More generally, $c'\ge\max_i(S_{i+s}-S_i)-2$ makes every
$\tau_i\ge-2$ and prohibits a positive-to-negative crossing.
Cyclicity then prohibits the opposite crossing too. All signs are
constant and the product rule determines them from $Kc'-sE$;
equality to zero is impossible under this one-sided bound.

For physical rows $mx_i+c=2^{e_i}x_{i+1}$ the forcing is
$c(2^{\tau_i}-1)$. At either crossing its odd positive numerator $n$
obeys $mn<|c|(2^{|\tau_i|}-1)$; the sign of $c$ fixes the direction.
This retains the multiplier and the full offset of every control.

This is a necessary condition on the same integer cycle. It does not
assert that legal critical returns are impossible, or that a rational
source whose differences are integral is itself integral.
