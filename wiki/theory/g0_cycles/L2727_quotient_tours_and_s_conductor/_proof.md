---
name: theory/g0_cycles/L2727_quotient_tours_and_s_conductor/_proof
desc: "Proof of signed quotient-tour reconstruction, the S-block commutator identity, and exact conductor-changing examples."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:00:00Z
---

# theory/g0_cycles/L2727_quotient_tours_and_s_conductor/_proof

***

Use the card's notation. The physical closed word has odd rational phases
with odd denominator. If $U_i=0$, then $x_i/x_{i+t}=2^{h_i}$.
Oddness forces $h_i=0$, hence equality of these phases; determinism of the
odd unit map then gives period dividing t, contrary to primitivity.
Thus every state $(h_i,U_i)$ is nonzero.

The height relation gives
$\alpha_i=e_i+\ell_i-\ell_{i+1}=e_{i+t}+r_i-r_{i+1}$.
If $h_{i+1}\ge0$ the first expression is at least one; otherwise
the second is. Exchanging the halves shows alpha is t-periodic, and
telescoping its first half gives total a. Thus its positivity and clock
are consequences of the physical word.

## Quotient tours

An edge satisfies

$$
2^{\alpha_i}U_{i+1}=3U_i+2^{\ell_i}-2^{r_i},\qquad
\alpha_i+\ell_{i+1}-\ell_i\ge1,\qquad
\alpha_i+r_{i+1}-r_i\ge1.
$$

Simultaneously negating both endpoint states exchanges $\ell$ and r,
negates the U equation, and exchanges the two inequalities. It preserves
edge validity. Choose each quotient representative with $h>0$, or with
$h=0,U>0$. An edge records its two quotient vertices, alpha, and the
product $\delta\in\{-1,1\}$ of its endpoint signs.

The original half path closes in the quotient. Its directed edge multiset
is balanced, and the product of its sign transports is $-1$. Every Euler
tour of that multiset starting at the same quotient vertex can therefore
be lifted from the same initial state: multiply the current sign by
$\delta$ at each step. Local edge validity is preserved and the final
state is the negative of the initial state. The tour retains t, a, and the
multiset of $|h|$ at the edge origins.

For a lifted path of states $0,\ldots,t$, construct

$$
e_i=\alpha_i+\ell_{i+1}-\ell_i,\qquad
e_{i+t}=\alpha_i+r_{i+1}-r_i\quad(0\le i<t).
$$

These are positive integers. The two half sums are $a+h_0$ and $a-h_0$;
their differences also give $h_{i+1}-h_i=e_{i+t}-e_i$. Hence the
prescribed heights are the literal physical half-heights. The positive
full word has the unique positive rational closed solution because
$2^{2a}>3^{2t}$. Its lifted difference satisfies the displayed recurrence
and antiperiodic boundary. That boundary-value problem is unique, since
its denominator is $2^a+3^t>0$. It is therefore the prescribed integer U.
The reconstructed word need not be primitive or have minimum at least 3;
those properties must be checked separately.

## The S commutator

S follows the sign-invariant edge map

$$
S_{i+1}=\frac{3S_i+1+2^{|h_i|}}{2^{\alpha_i}}.
$$

For a block X of length k and clock total b, composition gives

$$
F_X(S)=\frac{3^kS+N_X}{2^b},\qquad
N_X=\sum_{j<k}3^{k-1-j}2^{\alpha_0+\cdots+\alpha_{j-1}}
(1+2^{|h_j|}),
$$

where indices in the sum are relative to that block. This map depends only
on the quotient edges, not the lifted signs. Adjacent closed blocks A and B
can be exchanged without changing the rest of the quotient path or its
total sign transport. Their numerator contributions differ by

$$
N_{BA}-N_{AB}
=(2^{b_B}-3^{k_B})N_A-(2^{b_A}-3^{k_A})N_B
=D_BN_A-D_AN_B=C.
$$

A preceding clock total p multiplies this change by $2^p$, and r following
edges multiply it by $3^r$. The full S numerator therefore changes by
$3^r2^pC$. Since $\gcd(D,6)=1$, if the original numerator is divisible
by D, the new one is divisible by D exactly when C is. Propagating the
rational recurrence shows that S is integral at every phase precisely
when it is integral at the root: denominators of the closed solution
divide the odd number D, whereas division along an edge is dyadic.

If $C=0$, the rooted S value is unchanged. The rooted U and h also stay
unchanged under the lifted swap. Consequently
$x_0=2^{-\ell_0}(S_0+U_0)/2$ is unchanged. For a rational x with odd
denominator, $v_2(3x+1)$ uniquely determines the exponent leading to an
odd next phase. The two positive closed words thus have identical rooted
trajectories and identical exponent lists. Conversely, an identical rooted
word has identical S numerator, so the nonzero factor $3^r2^p$ forces
$C=0$. A nontrivial S-preserving swap must therefore have a nonzero
commutator divisible by D.

## Exact controls and limitation

The two complete small words in `evidence/assets/small_swaps.json` have
the following exact adjacent-return swaps; positions are zero-based half-path
vertices. The gcd column is $\gcd(N_S,D)$ before and after the swap.

| Full totals | D | Visits | C | Gcd before and after |
| --- | --- | --- | --- | --- |
| $(34,56)$ | 139295293 | $(5,8,13)$ | $-4464$ | $419\to1$ |
| $(40,64)$ | 808182895 | $(5,12,15)$ | $62256$ | $32435\to1$ |

Both retain full U and primitive physical words. These are conductor-loss
controls, not ordinary S sources; the first changed word has minimum below
3 and is not used as a minimum-bound counterexample.

The complete large word retained with L2726 has 242 triples of visits to
one quotient vertex. Of their adjacent-block swaps, 55 have $C=0$ and
give the identical word; all other 187 have $0<|C|<D$. Thus none of
these nontrivial local swaps can preserve ordinary S if it were present.
At visits $(98,107,235)$ the gcd changes from 1 to 929, with

$$
C=-1458046378193361087507385155342420140340502852497556163114355389529960.
$$

Both rooted physical words are primitive, have minimum greater than 3,
and retain full U. Reversing the swap loses that factor 929. These exact
examples rule out conductor invariance under full-U quotient rearrangement.
They do not rule out nonlocal changes with compensating commutators,
larger edge multisets, or a construction using ordinary S at every step.
