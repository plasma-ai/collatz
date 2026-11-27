---
name: theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_proof
desc: "Positive shadows force a coefficient lower bound at every large bit length; expanding returns contradict it by contraction."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T20:45:00Z
---

# theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_proof

***

This is the author proof of
[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_index|L1406's
specified prefix-coefficient obstruction]]. Use the definitions and families
on the statement page.

## Exact prefix transfer

If two rationals with odd denominators agree modulo 2^k, their first k
parities agree. Along a prefix with A odd steps, their difference after
t steps is 3^A2^(-t) times the original difference. This follows directly
by induction through the two affine branches.

The exact rational words at alpha and alpha+1 are

~~~text
0111111111001101101000,
1111111111011000000011.
~~~

Both have length 22 and 14 odd entries; both return to their rational
starts. Their common affine multiplier is m=3^14/2^22, with 1<m<2.
Set gamma=log_2 m, so 0<gamma<1. The first endpoint of (-18,-17)
enters (-7,-10,-5) after six steps with three odd entries, while the
second starts in its period-11 cycle with seven odd entries. Counting
periods and remainders gives

~~~text
|d_M-M/33|<=4 for M>=6.
~~~

These are the finite arithmetic inputs supplied by
[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_index|L1402's
return and shadow construction]]. They are also recomputed in the local
evidence.

## A positive coefficient at every large bit length

At the shadow start n_sh, the first p words are those of alpha and
alpha+1. At time p the pair is still adjacent with discrepancy zero and
is congruent to (-18,-17) modulo 2^M. It therefore has discrepancy
M/33+O(1) at time k=p+M. Since M=eps*ell/2+O(1), this is linear in ell.

The start has bit length exactly ell. For large ell, h(ell)<p, so its
coefficient is the value

~~~text
f_ell=phi(0,s_0,alpha words of length h(ell)).
~~~

Its Q is bounded because the initial valuations equal those on the fixed
rational cycle, and L=2ell log 2+O(1). Summing the assumed drift and using
coercivity at time k gives

~~~text
V_0>=c*d_k^2-C_0-C_1*k.
~~~

The little-o hypothesis at these shadow starts implies

~~~text
liminf_(ell->infinity) f_ell >= c*eps^2/(17424*(log 2)^2)>0.
~~~

Choose a_0>0 so that f_ell>=a_0 for every sufficiently large ell. This
is a lower bound at all those integer lengths, not just a subsequence.

## Returns compare coefficients at increasing lengths

At the return start, binary prefix transfer through 22R steps gives

~~~text
x=alpha+m^R(n_ret-alpha), Y=x+1, d=0,
ell'=bit_length(x)=ell+R*gamma+O(1).
~~~

If L_0 and L_1 are the initial and terminal logarithmic heights, then

~~~text
L_1/L_0 -> 1+delta, delta=eps*gamma/44>0.
~~~

After the return, k-22R binary digits still agree with the rational
cycles. Their excess above h(ell') is at least

~~~text
eps*[1/2-(1-eps)*gamma/44]*k+O(1),
~~~

which tends to infinity. Thus the terminal coefficient is exactly
f_(ell'), and the Q values at both ends are bounded. Summing drift over
22R=O(ell) steps, then dividing by L_1^2, gives

~~~text
f_(ell') <= q_ell*f_ell+e_ell,
q_ell -> (1+delta)^(-2)<1, e_ell -> 0.
~~~

The two stated return-family little-o hypotheses are used here. A
pointwise assertion with no specified limiting families would not suffice.

## Contraction contradiction

Choose qbar<1 larger than all sufficiently late q_ell. At all sufficiently
large ell, f_ell>0 and |e_ell|<a_0(1-qbar)/2. Starting at any such ell,
iterate the deterministic map ell->ell' defined by the return construction.
It strictly increases for all large ell, so all subsequent bounds apply.
After j iterations,

~~~text
f_(ell_j)<=qbar^j*f_(ell_0)+a_0/2.
~~~

The initial value is finite. For large j the right side is below a_0,
contradicting the shadow lower bound. No regularity or upper bound for the
coefficient sequence was used. All witnesses are positive integers; the
rational cycles supply only their finite prefixes.
