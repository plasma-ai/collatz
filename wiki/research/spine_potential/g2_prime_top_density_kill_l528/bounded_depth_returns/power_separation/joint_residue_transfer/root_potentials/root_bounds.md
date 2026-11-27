---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/root_bounds
title: "Canonical roots, time conventions and a finite prefix bound"
desc: "The canonical root identity and sufficient logarithmic consumer retain their logical direction; a complete search proves only a finite 64-bit bound."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:35:00Z
---

# Canonical roots, time conventions and a finite prefix bound

***

Let D={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d*z+2^d)/2^(d+1).
Write F(z) for time in blocks whose endpoints remain in D. Write Fplus(z)
for the same time plus the first block leaving D. For a finite run the
difference is d_exit+1. Both are infinite on an infinite run.

For a word with data (T,O,E), 2^T*f_w(R)=3^O*R+E. Its positive offset
obeys E/3^O<4: each normalized summand is at most (4/9)*(8/9)^j,
and the finite geometric sum is smaller than four. If the complete greedy
past from R to z has O>=K_b=min{k:3^k>2^(b+1)}, b=floor(log_2 z), then

```text
z=[E*2^(-T)]_(3^O), R=[-E*3^(-O)]_(2^T),
4<=R<2^T, R<z,
F(R)=T+F(z), Fplus(R)=T+Fplus(z).
```

The residues are least nonnegative representatives. At a literal first
boundary s=O-K_b is 0,1 or 2 and 3^O<=6*3^s*z, hence
2^T/(6*3^s)-4<R<2^T. These are the root content of L4100, not a
new future separation. For a repeated past u^n, data(u)=(t,o,E),
Q=3^o-2^t, L4758 gives

```text
Q*R+E=C*2^(nt), Q*z+E=C*3^(no),
C=[E*2^(-nt)]_Q, 4 divides C, Q/(6*3^s)<C<Q.
```

The lower bound on C uses the terminal equation. Dropping the offset
from the lower bound on R alone would not justify it. All actual cuts
retain the same root, n,C and original power.

## Sufficient consumer, with no claimed equivalence

Put eta_minus=(2log_2(3)-3)/3. The real growth bound gives
log_2 z>=log_2 R+eta_minus*T. Therefore a full hit with
F(z)>=M(b+1) implies

```text
F(R)>(1+M+M*eta_minus)*log_2 R.
```

If there is any finite c for which all sufficiently large ordinary roots
in D satisfy F(R)<=c*log_2 R, infinite positive P5 histories are impossible:
such a history strictly grows and eventually reaches the bound's range
with infinite F. Choosing M with 1+M+M*eta_minus>=c also excludes
all sufficiently large full M-hit bands. The finitely many smaller roots
have finite futures by the same contradiction, and meet only finitely many
bands. Qualitative finiteness of every F does not supply a uniform c here.
Neither implication supplies an unrestricted-H2 induced system.

## Exact finite enumeration

The evidence proves Fplus(R)<(163/100)*log_2 R for every ordinary
4<=R<2^64 in D. Its depth-first tree stores (T,O,r,z), where
r is the least nonnegative representative modulo 2^T and
z=(3^O*r+E)/2^T. Appending depth d chooses the unique

```text
k=(2^d-z)*(3^O)^(-1) modulo 2^(d+1),
r'=r+2^T*k, T'=T+d+1.
```

The representatives never decrease, so r'>=2^64 prunes permanently.
A hypothetical first violation of the displayed bound has T>log_2 R,
so its least representative is R itself. Its time is at most
(163/100)*64+4<132. Thus the time cap 132 cannot hide a first violation.
The complete search visits 720095 nodes and has maximum time 87;
at every time its minimum r obeys the integer comparison r^163>2^(100T).
These are exact endpoint times, not a profile for time at least T.

Direct replay also checks all 49152 members of D below 2^18. Thirty
retained larger ordinary examples are individual witnesses, not a complete
96-bit enumeration. One has R=136674472, accepted word 323222322323,
F=41 and Fplus=44. The finite bound excludes full boundary hits in
3<=b<=63 using the preceding necessary root inequality, but says nothing
about eventual empty bands or a universal logarithmic constant.

For a=40806 and 1778076, the exact-power accepted words are 3232 and
2232232. Their accepted times are 14 and 23; exit-inclusive times are
18 and 27. Their roots have corresponding times 163241/163245 and
7112330/7112334. These conventions must not be interchanged.

The signed map fixes z=4, so no finite positive-map census bound is
imported for it. The literal quinary prefix 332223 from 14743768 to
214550063188 has (T,O)=(21,15) and fails the canonical boundary-height
premise; the evidence keeps its actual integer cuts.
