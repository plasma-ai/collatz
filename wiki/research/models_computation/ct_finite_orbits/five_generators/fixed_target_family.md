---
name: research/models_computation/ct_finite_orbits/five_generators/fixed_target_family
title: Four fixed swaps and one varying target progression
desc: |
  Four swaps stay fixed while the target of the fifth ranges over
  nested progressions. Removing any one swap leaves only finite orbits.
tags: []
sources: []
created: 2026-12-16T17:05:37Z
updated: 2026-12-16T17:05:37Z
---

# Four fixed swaps and one varying target progression

***

Part of the [[research/models_computation/ct_finite_orbits/five_generators/_index|five-generator proof]].

**Theorem.** There exist four fixed canonical class transpositions
and positive integer constants $i,M,\beta,\gamma,q$, with
$q>1$, for which the following problem is $\Pi^0_2$-complete.
Given $m\ge1$, decide whether every orbit is finite after adding
the single class transposition
$$
 i+Mt\quad\longleftrightarrow\quad
 q^m(\beta+\gamma t),\qquad t\in\mathbb Z .
$$
All five swaps are distinct. The target progressions are nested,
each of index $q$ in its predecessor, with empty intersection.
Deleting **any one** of the five leaves only finite orbits for every m.

Here “fixed” means that the very same two progressions are exchanged
for every input m. For example, $3t+1\leftrightarrow3t+2$ would be
a fixed swap. In the theorem the four fixed pairs are much larger.
For the fifth swap the only input is the exponent m. Once m is
chosen, all five rules stay constant throughout every orbit.

We use the notation and lemmas of [[research/models_computation/ct_finite_orbits/five_generators/_index|the five-swap proof]].
In particular $M$ here is the source modulus, unrelated to the
input scaling in that proof.

## Put the input in G

Use the [[research/models_computation/ct_finite_orbits/five_generators/coefficient|fixed arithmetic source]]. Choose $4\mid T$
and every prime of d above 100, as in the five-swap proof. These
choices precede the encoding of the input. With
$$
 e=\operatorname{lcm}_{p\text{ designated}}(p-1)=55440,
 \qquad k=1+em ,
$$
uniform halting remains hard for the first-success update
$$
                  n\longmapsto T^j n+k r_j n/d.
$$
Indeed the coefficient in the fixed-source proof is prescribed
modulo powers of primes of d only. Since $(d,e)=1$, impose
$k\equiv1\pmod e$ simultaneously by CRT and take $k>1$.

Change just one row of the [[research/models_computation/ct_finite_orbits/five_generators/counters|counter argument]].
Keep the G tests and replace its increments by
$$
            \Delta Y=k,\qquad \Delta Q=-2,\qquad
            \Delta L=2rk+2du .
$$
Its remaining independent coordinates stay fixed.
Here are the changes to the argument.

* Without C the invariant is now $kW+dN$. It bounds N at G
  since $W\ge0$ there. The proof without G is unchanged.
* The even marker and the deletion of premature B paths still
  apply. All G edges have $X=Z=V=0$ and increase N by $2k$.
  They must exhaust the quotient. At the successful test the
  full block adds $k r_j n/(2d)$ to Y, giving the stated update
  after the B block. The energy before the test is unchanged.
* In a halting projected component, a path to the terminal label
  contains at most $N_* /(2k)$ G steps. The bound on W becomes
  $W_*-N_* /(T-1)\le W\le W_*+dN_*/k$.
* For independence of the displacements, the equations for zero
  displacement now give $g_0=(1-T)c_0/(2k)$ and
  $h_0=(T-1)c_0/k$. Thus $(k+d(T-1))c_0=0$, as required.

## A fixed scale for all m

Choose the parameters for the five-swap construction once. Write
$G_1$ for the multiplier at coefficient 1, choosing $hG_1$
larger than all four other physical slopes. Use
$$
             q=(3\cdot 11\cdot 23^{4r})^e,\qquad
             G=G_1q^m .
$$
The valuations of G at $p_Y=11,p_L=23,3$ become
$k,4rk+4du,k-4U$, respectively. No other valuation changes.
At each designated prime the normalized unit of q is 1 modulo
that prime, by the definition of e. Here $55440=2^4\cdot3^2\cdot5\cdot7\cdot11$.
Thus all one-step unit requirements still hold. Higher precisions at the beginning of
each C block follow by exactly the same scaling as before. Indeed
the G count is still $Q/2$, and the successful B count is
$(T s+kQ)/2$ for a C block of length s. Both counts remain
multiples of the unit-group orders used there. The relation
$v_3(x)=2UQ+Y$ persists on genuine paths. The B reserve estimate
uses the actual next size, which is still at least T times the
previous size. No new denominator conditions arise.

All physical source progressions can therefore be fixed. In
particular the source tests for the fifth swap are independent
of m. The target label modulo 5 follows from $G\equiv1\bmod5$,
and the target label modulo 4 follows from $v_2(G)=0$ and
$z\equiv1\bmod4$ at the source. Optional source bounds at
otherwise unrestricted primes can be taken nonpositive.

## A cut with no additive constant

We adjust the [[research/models_computation/ct_finite_orbits/five_generators/progressions|common cut]] to put the target
center h at zero. Add 43 to the designated primes. This leaves $e$
unchanged since $42\mid e$. Choose
$$
 h\equiv f\equiv-1\pmod{43},\qquad v_{43}(1+f)=1,
 \qquad B\equiv G_1\equiv1\pmod{43}.
$$
For example take local values $h=f=42$ and
$C=1+(1+h)/(hf)$, to sufficiently high precision. Then
$R\equiv1$ and $A,B,C,H,G$ are all 1 at this prime. Impose
$z\equiv0\bmod43$ at the D source. Taking the initial payload
$x\equiv-1\bmod43$ preserves this at both $O(x)$ and $S(x)$.
At other sources we can require integrality at 43. This new prime
is included when computing the reserve and lattice denominator.

Use the source lattices of the common-cut lemma except that for
F we use $1+(h-1)\mathbb Z$. Indeed the F sources on genuine
paths satisfy this stronger lattice. At the designated primes the
necessary divisibility is
$$
                 v_p(z-1)\ge v_p(h-1).
$$
At each odd designated prime choose the indicated local values
so that $v_p(h-1)=\min(0,v_p(h))$, so both $z=1+x$ and
$z=h(1+x)$ work by integrality of the payload. At 2 both are
odd and $v_2(h-1)=1$. Outside the designated primes the
unchanged reserve argument applies.

After choosing $M_0$, take $0<\delta=h-1<1/M_0$ and
$f>10M_0$, using the same rational approximation argument.
The cut h and its preimage under each map have no source in
the closed interval between them.

* For D the interval is $[1,h]$. Its lattice step is
  $(1+f)\delta/M_0>\delta$, and 1 is excluded at 43.
* For E it is $[h,h+\delta/a]$. The step $f\delta/M_0$
  exceeds its length and h is excluded at Y.
* For F it is $[1,h]$. The only lattice candidates are the
  endpoints, excluded by the source test modulo 37.
* For $B',G'$ it is again $[1,h]$. The step $1/M_0$
  exceeds its length and 1 is excluded at X.

Write the fifth source as $z_0+\rho t$, starting immediately
above h. In addition to the four fixed pairs and the fifth
source shifted by the cut, clear the denominators of
$hG_1(z_0-1)$ and $hG_1\rho$ by the common scale $D_0$.
Their scaled values give $\beta,\gamma$, respectively.
The fifth target now has exactly the form in the theorem.

For nesting, let $\mathcal X=z_0-1+\rho\mathbb Z$ be the set of
source payloads. Then $q\mathcal X\subseteq\mathcal X$.
The lattice $M_0^{-1}\mathbb Z$ and all valuation lower bounds on
the payload are preserved by integer multiplication. The residues
at 5, 37, X, Z, K and P are preserved since q is 1 at these primes,
using the unit after dividing by $p_P^{2d-1}$ at P. At 2 the
payload remains divisible by four. Any extra nonpositive bounds
on $z=1+x$ are preserved too. This proves nesting. After scaling, the target is $D_0hG_1 q^m\mathcal X$.
The target step increases by a factor q, and a common point would be divisible
by all powers of q. Zero is excluded since $0\notin\mathcal X$.

## Every proper subfamily

The [[research/models_computation/ct_finite_orbits/five_generators/charts|chart argument]] permits missing edges.
Without F there is no passage implementing C. Without D or without E,
a strip on S and L has at most one edge, so no two distinct S points
can be linked through it. Again there is no nontrivial C passage.
The no-C argument proves finiteness in all three cases. Without
the fifth swap use the no-G argument.

Finally delete B. In a component with both C and G the same
projection gives a partial function. An infinite trajectory would
use G infinitely often. But a G block ends at $X=Z=0$ with
$Y>0$, and B is the only possible next move once G is exhausted.
Thus all trajectories terminate and the terminal bounds apply.
This proves the deletion claim. The finite-closed-set certificate
from the main proof gives the upper bound.
