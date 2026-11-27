---
name: theory/g1_tower/L3807_all_cut_alignment_charge/_proof
desc: Every prefix cut pays a coupled source-bank and endpoint-alignment charge, leaving a bounded set of large ternary jumps as explicit exceptions.
tags: []
sources: []
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:10:00Z
---

# theory/g1_tower/L3807_all_cut_alignment_charge/_proof

***

Use L3806's main-case notation at ANY e<j, without N_e=o(N_j). Put

```text
m=m_j, N=N_j, omega=W/2^N,
eta=1-U_e/U_j, gamma=max(1,abs(q_j)),
Lambda=tau+r_minus/r=2^(L-s)/(r abs(Q)).
```

In particular `a_next <= Lambda < a_next+2`. The main-case bound in
L3798, before combining it with the saturated cases, gives

```text
abs(q_j+m eta) <= (m+1)omega.                          (11)
```

The first omitted toll gives a second, exact inequality:

```text
eta >= (U_e/U_j) C_e/(3^D_e m_e).                      (12)
```

Since gamma>=1, (11)--(12) imply

```text
(U_e/U_j) C_e/(3^D_e m_e)
 <= [gamma+(m+1)omega]/m
 <= gamma[1+(m+1)omega]/m.
```

Consequently the source-bank and endpoint-alignment charges obey

```text
m_e gamma >= C_e(U_e/U_j)m /
                  [3^D_e(1+(m+1)omega)].             (13)
```

The exact price formula and P0>=2^N_e m_e now give

```text
Lambda = (P0/2^N_e)3^z gamma/omega
 >= C_e(U_e/U_j)3^(z-D_e)m /
                  [omega(1+(m+1)omega)].             (14)
```

This is a necessary condition, not an existence theorem. It retains the
first omitted edge, full source price, actual endpoint shift and one full
primitive gcd. No content divisor, quotient or gamma was chosen independently.

For omega<=2^(-delta N), delta>0, use U_e/U_j>=2^(-E_j) and

```text
m/[1+(m+1)2^(-delta N)] >= min(m,2^(delta N))/3.
```

Equations (13)--(14) yield the uniform necessary condition

```text
log2(a_next+2) > delta N + min(log2 m,delta N)
                  -a D_e-E_j+log2 C_e+a z-log2 3.     (15)
```

Unlike the sublinear-cut alignment bound, (15) covers macroscopic source cuts.
It does not say that the endpoint shift itself must be large there: a large
m_e can pay the product in (13). That distinction is essential.

For the stated infinite path put delta_i=C_i/(2^K_i m_(i+1)).
Positivity gives 0<delta_i<1, and the floor gives
delta_i<=2^(-.049K_i). Hence
E_j=sum_(i<j)-log2(1-delta_i)=o(j)=o(N_j).
This retains one fixed M rather than changing the source at each endpoint.
On its branch with
log2 m_j>=delta N_j, all cuts with D_e<=delta N_j/(2a) therefore require

```text
log2(a_next+2) > (3delta/2)N_j-o(N_j).                (16)
```

The exact identity log2(m_j/M)=aS_j-N_j+E_j and E_j>=0 show
that the growth envelope implies S_j<=N_j+c/a. Thus at most

```text
(2a/delta)(1+c/(aN_j))                              (17)
```

cuts can escape this last estimate by having D_e>delta N_j/(2a).
The number of such indices is bounded, but their locations, phases and
coefficient heights are not. Also (16) is not an upper bound on continued
fractions. It does not exclude even the nonexceptional cuts on its own.

The first omitted positive toll is essential in (12); a negative toll does
not obey that lower bound. A multiplier-five analogue of the necessary charge
would not supply the ternary closing margin .99-.6 log2(3)>0. No signed-cycle
or multiplier-five exclusion follows from this statement.

**Verification scope.** Author-recorded argument, with finite controls only; no independent tier is inferred.
