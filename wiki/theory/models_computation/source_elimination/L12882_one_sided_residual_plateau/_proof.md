---
name: theory/models_computation/source_elimination/L12882_one_sided_residual_plateau/_proof
title: "One-sided primitive residual descent fails: proof"
desc: "An infinite ordinary family obstructs strict one-sided primitive-residual descent; coordinated cancellation can increase the source."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# One-sided primitive residual descent fails: proof

***

Write E(x)=x/2 and O(x)=(3x+1)/2, used only at the actual parity.
For affine endpoints X=az+b and Y=cz+d with positive rational slopes, put

```text
r_X=(1-b)/a, q_X=1/a, r_Y=(1-d)/c, q_Y=1/c,
q_Y/q_X=U/V in lowest positive terms,
N_c=U(Y-1)-V(X-1).
```

Then N_c is an integer at ordinary integral endpoints and
(r_X-r_Y)/q_X=N_c/V. Thus N_c=0 is precisely equality of the two
affine preimages of 1. The native updates of (r,q) are

```text
E: (r,q) -> (r+q,2q),
O: (r,q) -> (r-2q/3,2q/3).
```

More generally for O(x)=(m*x+c)/2 with odd m,c, set beta=m+c-2.
Substitution gives these primitive integer updates; division is componentwise.

| Advanced side | Divisor g | New (N_c,U,V) |
| --- | --- | --- |
| Source E | gcd(U,2V) | (N_c+V,U,2V)/g |
| Source O | gcd(mU,2V) | (m*N_c-beta*V,mU,2V)/g |
| Head E | gcd(2U,V) | (N_c-U,2U,V)/g |
| Head O | gcd(2U,mV) | (m*N_c+beta*U,2U,mV)/g |

The indicated division of N_c is exact because the updated endpoints
are integers. Keep q_X as well: it is needed to test actual source decrease.

For the stated family the source begins OO and the head begins EE.
After the first source O,

```text
X=(3u+4)/2, Y=1+u/2, (N_c,U,V)=(-1,3,1).
```

A strict reduction of |N_c| would have to give zero. An E/O word taking
an integer to an integer must be native there: at its first wrong parity
the reduced denominator acquires a factor 2; every subsequent letter
increases that denominator's binary valuation, since its numerator stays
odd. The same argument applies to rationals with odd reduced denominator.

If the source alone achieved zero, its whole prefix from 1+u would send
the formal input 1 to 1. Its first letter O sends 1 to 2, so one letter
does not suffice. Every longer actual source prefix starts OO, whereas
the native path of 1 starts OE. The preceding denominator argument
excludes every length.

The fixed source root after its first O is -2/3. A head-only zero would
therefore require a head word taking 1+(-2/3)/2=2/3 to 1. The native
odd-denominator rational path starts 2/3 -> 1/3 -> 1, with letters EO;
the actual head starts EE. Zero or one head letters do not reach 1
from 2/3, and every longer word violates its second parity. This excludes
all head-only lengths. No asymptotic or finite search is used.

On u=6 modulo 64, the indicated two actual prefixes give

```text
source OO:      X'=(9u+14)/4,
head EEOEO:    Y'=(9u+74)/64,
r=-10/9,       X'-1=(9u+10)/4,
(Y'-1)/(X'-1)=1/16.
```

Their equal roots give zero residual, but X'-1>u. At u=6 the
endpoints are 17 and 2. A coordinated block escapes the one-sided
obstruction without giving a decreasing source rank.

**Scope and controls.** Ordinary integrality supplies the integer residual
and the wrong-parity argument. The update algebra also holds for 3x-1
and 5x+1, so it alone cannot force Collatz admission. The claim rules out
one prescribed potential rule; it does not exclude later source descent,
an actual merger, a different paid original or a nonmonotone residual path.
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/signature_controls|The control calculations retain exact crossings and terminal-head membership]].
