---
name: theory/models_computation/L5113_no_continuous_binary_burst_flow/_proof
desc: "Expanding parity words give dense negative binary centers and genuine positive integer paths that contradict a continuous decaying leading profile."
tags: []
sources: []
created: 2026-10-26T08:45:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L5113_no_continuous_binary_burst_flow/_proof

***

Use the shortcut map T(n)=n/2 on even integers and T(n)=(3n+1)/2
on odd integers. Its extension to the 2-adic integers uses the same parity
branches. The actual witnesses below are positive ordinary integers.

## Complete bursts

If n+1=2^k 3^s v with v prime to 6, the consecutive odd run has exactly
k steps: after i of them its value plus one is 3^i(n+1)/2^i. The exit
is therefore 3^(k+s)v-1. After removing its powers of two, the next odd
integer is P(n)=oddpart(3^(k+s)v-1). Thus pi(P(n))=Q(pi(n)). The
fiber of (j,v) consists of 2^i 3^(j-i)v-1, 1<=i<=j; the terminal
fiber (1,1) is the singleton {1}.

## Expanding centers in every binary ball

Fix j>=1 and any odd residue v0 modulo 2^R, with R>=1. Choose a positive
representative of this residue prime to 3. Start n0=2^j v0-1 and read a
parity prefix of length at least j+R+1. It begins with j odd letters and
an even letter. Append K odd letters and one even letter, choosing K
large enough that 3^o>2^L for the complete word, where o is its number
of odd letters and L its length. This is possible because increasing K
multiplies the ratio by 3/2. The final two letters are 10.

The affine map associated with this word is

\[
 F(n)=\frac{3^o n+B}{2^L},\qquad
 c=-\frac{B}{3^o-2^L},\qquad z=\frac{c+1}{2^j}.             \tag{1}
\]

Here B>0. A parity word of length L selects one residue class modulo
2^L: compose its inverse branches x->2x and x->(2x-1)/3. Their
composition is (2^L x-B)/3^o. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Since c=-B/3^o modulo 2^L, the fixed
point c follows the specified parity word. Its first j letters are odd
and the next is even, so v2(c+1)=j. The prefix also gives
z=v0 modulo 2^R.

Both denominators in (1), after reduction, are odd and prime to 3. The
last odd letter is in position L-2, positions starting at zero, so
B=2^(L-2) modulo 3. Consequently

    c=B/2^L=1 modulo 3,

and z is a ternary unit. To see its sign, list the odd positions as
s_1<...<s_o. Then s_i>=i-1 and

\[
 B=\sum_{i=1}^{o}3^{o-i}2^{s_i}
   \ge 3^o-2^o > 3^o-2^L>0.                               \tag{2}
\]

The strict inequality uses the presence of an even letter. It follows
that c<-1 and z<0. The construction works for every prescribed odd
binary residue. Thus the resulting negative rational centers z are
dense in the odd 2-adic integers.

## Positive integer approximants

Fix one word and center z. For q tending to infinity, choose positive
ordinary integers v_q tending to infinity with

    v_q=z modulo 2^(L+q),   gcd(v_q,3)=1.

CRT allows the ternary restriction, and adding arbitrarily large
multiples of 3*2^(L+q) gives the ordinary real growth. Let
n_q=2^j v_q-1. These integers follow the chosen finite parity word.
Write their endpoints as n'_q=F(n_q). The endpoint is binary-close to
c with v2(n'_q+1)=j. The final 10 gives n'_q=1 modulo 3 independently
of n_q. Hence pi(n'_q)=(j,v'_q), where

\[
 v'_q=z+A(v_q-z),\qquad A=3^o/2^L>1.                       \tag{3}
\]

The word starts at an odd integer and ends after its final even run, so
it is a concatenation of complete bursts. For large q all intermediate
integers are large and positive: each fixed prefix is an affine map with
strictly positive real slope. The resulting Q path avoids (1,1).

Both v_q and v'_q approach z in the binary topology, whereas
v'_q/v_q tends to A in the real topology. The assumed monotonicity along
the actual Q path gives

    w(j,v'_q)>=w(j,v_q).                                   (4)

If phi(z)>0, the stated asymptotic form and continuity instead give

\[
 \frac{w(j,v'_q)}{w(j,v_q)}\longrightarrow A^{-p}<1,          \tag{5}
\]

contradicting (4). Therefore phi vanishes at every constructed center.
Density and continuity imply phi=0 throughout the odd 2-adic integers.

## Concrete correction failures

For even M divisible by 3 and t>=1, direct integer factorization gives

    Q(2,8Mt-1)=(2,9Mt-1).                                 (6)

A positive multiplier constant on each residue class modulo M cannot
repair a decaying power of v on this edge, since both units are -1
modulo M and the target is larger.

Damping near the center -1 by theta^v2(v+1), 0<theta<1, is more
flexible than (6), but fails on

    Q(3,64t+29)=(3,108t+49),   t>=0, t != 1 modulo 3.       (7)

The two v+1 valuations are both one. Damping each j at its
one-even-step center using theta^v2((3^j-2^(j+1))v+1) still fails on

    Q(6,1057+6144t)=(6,1505+8748t),   t>=0.                (8)

Both valuations of 601v+1 are one. The successor in (8) is
(729v+7)/512 and the branch has three even steps. These formulas use
positive odd ternary units, and their verification requires only the
displayed affine expressions and powers of two. The general theorem
explains why a nonzero continuous product of such binary dampers also
fails as a leading profile.

## Scope, controls, and integrality

The theorem is conditional on monotonicity, and excludes one class of
arithmetic potentials. It does not construct a potential or prove
convergence. Profiles without the asymptotic form, including ones with
essential dependence on real height, remain outside its hypotheses.
It makes no density claim about joint binary and ternary centers.

The positive integers v_q are indispensable: the negative rational centers
are comparison points, not Collatz counterexamples. The endpoint relation
and the source and target ternary restrictions give genuine integer
quotient paths on which the proposed potential must obey (4).

The 3x-1 complete bursts have cycles 5->5 and 17->41->17; the 5x+1
bursts have cycles 13->13 and 17->27->17. Any strictly positive sourced
flow would strictly increase around one of these cycles and is therefore
impossible. Those controls are consistent with a method obstruction;
no coefficient-independent convergence assertion is being made.
