---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/finite_controls
title: "Exact controls and limits of the phase-bank tests"
desc: "Completed sources, infinite-future glide certificates, quotient prefixes and phase-sensitive counterexamples delimit the retained bank without replacing the fixed ordinary source."
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:20:00Z
---

# Exact controls and limits of the phase-bank tests

***

All computations on this page are reconstructed by the adjacent
[evidence entry point](evidence/main.py). Arithmetic deciding an
equality or inequality is integer or rational. No quadrature decides
the stated bounds. Finite successful tests do not imply PB.

## Complete mass and window checks

The retained-bank tests use cuts 4,8,16,32,64,128,256 and all scales
r=0,...,4 on complete sources 1,16,27,2^14,(4^8-1)/3, the signed
positive cycle through 5 with V=3, and the quinary cycle through 13
with V=2. They also use the quadratic tape, a retained formal marking
and [1,2,3], the last with cuts 2,3. There are 325 exact systems
and 275 exact paid window identities. Each completed actual source
is checked against the bounded-history polynomial certificate.
The window identity holds at every cut; endpoint full-pd flags
are separately recorded, not inferred from the identity.

At each cut take the first J with 4^J>N. A finite positive Taylor
sum shows exp(7/5)>4, hence log 4<7/5. Consequently the exact
rational number

```text
(7/5)sum_(r<J)v_(N,r)+N4^(-J)
```

is a certified upper bound for M_N. With the retained cut sequence
above, the evidence gives

| Source | Certified upper bound for M_256 |
| --- | --- |
| 1 | less than 5/2 |
| 16 | less than 16/5 |
| 27 | less than 16/3 |

These are upper bounds, not values of M_256 or limits. Since
M_A>=log 2 for A>=1, subtracting log 2 pays the complete source-phase
two-component debt from any earlier cut A. The initial slack is not
omitted when the window identities are telescoped.

On x_t=4(t+5)^2+1, every depth is 1, but for fixed h>0 the
difference is strictly increasing in t. Thus all coherent supports
are {0}, as are all retained banks. The exact cost is
Nlambda/(1+Nlambda), equal to 1/2 at N=4^r. This all-N calculation
refutes the relaxed supplier after forcing is removed. The tape
fails T(x_t)=x_(t+1) immediately. The formal marking takes values
1 or 2; its full pd condition is decided by its next symbol, because
all depths are 0 or 1. It is explicitly a non-orbit marking. Similar
finite costs on a marking and source 27 are no arithmetic distinction.

## Full shallow times on finite glides

A glide prefix has x_t>=n until its next state first falls below n.
Full pd, not a finite-window proxy, is certified as follows. For
any ternary state x,

```text
T^h(x)+1<=(3/2)^h(x+1).
```

With d=v2(x+1), choose H for which
(x+1)^3 27^H<=2^(3d)32^H. The inequality persists for every h>=H.
It implies d_(k+h)<=d+floor(2h/3) there. Explicitly check the
finitely many h<=H as well. In the retained instances
H=13*bit_length(x+1) passes the displayed integer test. The
certificate never extrapolates a short numerical shallow window.

Let G be the glide length and X the number of unordered equal-lag,
equal-difference pairs within that prefix, summed over positive lags.

| n | G | X | Full pd starts of depth at most 2 within the glide |
| --- | --- | --- | --- |
| 27 | 59 | 16 | 20 |
| 703 | 81 | 0 | 25 |
| 10087 | 105 | 0 | 33 |
| 63728127 | 376 | 0 | 122 |
| 12235060455 | 547 | 0 | 145 |
| 2081751768559 | 606 | 0 | 172 |

These prefixes are distinct and the labels are literal; no record
classification is assumed. They defeat a proposed inference that
many shallow starts instantly supply collisions. They do not
refute a source-dependent eventual estimate: changing n changes
the permitted initial charge, and later windows may pay it.

The necessary selected-energy statement is
[[theory/g2_divergence/L4818_selected_correlation_energy_requirement/_index|L4818]].
For R=sum_(h>0,(h,delta) in S)a_N(h,delta)^2 and b<=epsilon<1,
R>=[lambda N-epsilon/(1-epsilon)]/(2lambda^2). At N=4^r a small
cost requires R at least (1/2-o(1))N^2, not merely one collision.

## Transport births and deaths

For the map with odd multiplier a and sign c, a pair x,x+delta has
successor difference

```text
a^e delta/2                         on equal parities e,e,
((a-1)x+a delta+c)/2                 on even,odd,
(-(a-1)x+delta-c)/2                  on odd,even.
```

These formulas retain the base state on mixed parities. For two
distinct starts with the same nonzero difference, persistence is
exactly the same-parity even-difference condition of L4813. Its
lifetime bound is not a bound on all new collision creation.
If X,X' count equal-difference pairs before and after a simultaneous
shift, then X'-X=B-D with B births and D deaths. The two terms
need not be small even though the autocorrelation difference is
just the two endpoint terms in equation (2) on the bank page.
For N=128 and lags at most 16, the retained tests give

| Source | Births | Deaths |
| --- | --- | --- |
| ternary 27 | 619 | 16 |
| ternary 16 | 1396 | 0 |
| quinary cycle through 1 | 3532 | 3460 |

The quinary cycle 1,3,8,4,2 has lag-two differences
7,1,-6,-3,1. Repeating its collision classes gives order N^2
births and deaths whose difference can be small. These are all-pair
shift events, not the appearance of a new prefix-Gram column.
Also the full-shallow indicator need not persist on shifting;
restricting these identities adds its explicit membership changes.
An old eligible bank column remains available when its shifted
witness collision dies. It cannot be deleted on the lifetime bound.

The exact transport law was exhausted on 153085 positive quadruples
for each of (a,c)=(3,1),(3,-1),(5,1), with nonzero differences from
-30 through 30 and positive endpoints below the specified starting
range of 80. Further controls check 36 Schur windows, 24 critical
energy instances, 60 centered trials and their invariant rational
column rescalings, and 27 parity cross-block identities. The proofs,
rather than this finite exhaustion, establish the universal algebra.

## Finite quotients do not replace the source

Another first test uses T_q(x)=T(x) modulo 2^q on representatives
0,...,2^q-1, with initial n<2^q. Its finite history is ultimately
periodic with K_q,p_q. It agrees with the original history until
the first wrap; the height bound supplies a conservative common
prefix length tending to infinity for fixed n as q grows.

| n | q | K_q | p_q | First wrapping step |
| --- | --- | --- | --- | --- |
| 27 | 5 | 13 | 2 | 0 |
| 27 | 8 | 4 | 14 | 16 |
| 27 | 12 | 66 | 2 | 44 |
| 27 | 16 | 69 | 2 | none |
| 21845 | 15 | 1 | 1 | 0 |
| 21845 | 16 | 15 | 2 | none |

The values are verified directly by the local evidence. For a
common prefix the finite-period denominator D(s)=1-s^(p_q) gives
a mass bound log(2+2K_q+2p_q): at each spatial state the squared
norm of (1-s^p) times a finite interval of consecutive cycle times
is at most 2; transient monomials contribute at most 2 each.
Jensen's inequality for log and integral log|D|=0 then give the
bound. This trial is not asserted to have the required shallow
coherent support or to define the retained bank.

A bounded K_q+p_q on cofinally many q would already force the
ordinary source bounded. Choose one repeated pair K,p from those
finitely many possibilities. For sufficiently large q, the common
prefix includes K+p, so x_K=x_(K+p). Conversely a bounded ordinary
source is unchanged in every sufficiently large quotient. Thus
this quotient criterion is another exact formulation, without a
bound supplying it. Changing quotient representatives alone does
not solve the original arithmetic problem.

## Scope of the global alternatives

Escape x_t to infinity does not imply summability of sum 1/x_t.
A cocycle argument requiring that summability still needs a rate.
A time separation estimate proportional to lag h does not follow
from a finite-word spatial bound. Likewise, the bijection between
length-N parity words and all residues modulo 2^N does not give
uniformity over the smaller set of fixed seeds below 2^b when
N>b. None is a premise of the retained bank.

Finite glide data do not force an odd-step density of 3/4. A
reformulation equivalent to L528 is not, by that equivalence alone,
a theorem that its method cannot succeed. For a positive ternary
cycle 2^p>3^o; real convergence of an inverse-parity expansion with
the opposite exponential balance would exclude that bounded
control. No unjustified convergence assertion or external analytic
theorem is imported here.
