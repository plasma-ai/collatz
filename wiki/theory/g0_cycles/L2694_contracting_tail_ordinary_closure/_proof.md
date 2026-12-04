---
name: theory/g0_cycles/L2694_contracting_tail_ordinary_closure/_proof
desc: "Connector-dependent affine elimination, an arbitrary ordered tail, and four complete integer remainders."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
created: 2026-10-27T19:40:49Z
updated: 2026-10-27T19:40:49Z
---

# theory/g0_cycles/L2694_contracting_tail_ordinary_closure/_proof

***

This author-recorded proof uses [[../library/rhin_1987_pade_effective_measures/proposition|Rhin’s published all-height logarithmic inequality]] with exponent 13.3. The source statement is checked in the library; its original proof is not reverified here. The result is a scoped source exclusion.

## Statement

[[theory/g0_cycles/L2693_two_loop_ordinary_closure/_index|L2693 supplies the original paired signed path and its antiperiodic seam]]. Its second-coordinate blocks are:

```
P=(1,1,1,2,2,1,1,1,1,1,1,1,1,2),
A=(1,2), M=(1,2,1,1,1,9), Z=(1,1,3).
```

For n>=0 let v=P A^n M W Z, where W is any positive exponent word of
length L and total s, including the empty word. Suppose

```
5s >= 9L,              0 <= rho(W)/2^s <= 4.
```

Set t=23+2n+L, a=40+3n+s, D=2^a-3^t. If D>0, there is no integer
Y satisfying v(Y)=8Y+1. This assertion imposes no bounded number of blocks
or repeated-letter groups inside W. In particular it excludes the actual
full-U sources obtained by substituting any concatenation of compatible
paired loops at (h,U)=(3,-5) meeting these two tail bounds.

## Exact ordinary divisor, without artificial factors

The affine physical maps of the prefix, middle and suffix are

```
P(Y)=(4782969Y+6921929)/131072,
A(Y)=(9Y+5)/8,
M(Y)=(729Y+925)/32768,
Z(Y)=(27Y+19)/32.
```

Put c=841921/531441. Composing P, A^n and M gives

```
M(A^n(P(Y)))=(3486784401/4294967296)*(9/8)^n*(Y+c)-85/1024.
```

Write W(Y)=lambda Y+beta, lambda=3^L/2^s, beta=rho(W)/2^s.
The seam v(Y)=8Y+1 is equivalent to D Y=g, where
g=rho(v)-2^(a-3). Direct composition gives the integer identity

```
531441 g+841921 D = 2^(3n+22) J(W),
J(W)=213629996032*2^s
     +14693280768*rho(W)-1219657095*3^L.                 (1)
```

Equivalently D(531441Y+841921)=2^(3n+22)J(W).
Since 531441=3^12 and gcd(6,D)=1, (1) proves the biconditional

```
Y is an integer  iff  D divides J(W).                   (2)
```

No auxiliary prime is divided out and no squarefree assumption is used.
For W=C^m with C=(1,3), L2693's displayed E_m equals 7J(W).
For a three-loop elimination an extra common factor 288 is a unit modulo D. Removing it preserves the ordinary divisor test and permits the uniform coefficient bound below.

The two tail inequalities imply 0<lambda<=1, 0<=beta<=4. Hence

```
0 < 212410338937 <= J(W)/2^s
  <= 213629996032+4*14693280768
   = 272403119104 < 2^38.                              (3)
```

## A uniform logarithmic tail and a finite integer remainder

If D>0 divides J(W), put delta=D/2^a. By (3),

```
0<delta<1/(4*8^n),
0<Lambda=a log 2-t log 3=-log(1-delta)<2delta<1/(2*8^n)<log 2.
```

Since 3^5<2^8, this yields a<(8/5)t+1, and substitution gives

```
5s-8L < n-11.
```

But 5s>=9L, so L<n-11, t<3n+12 and a<5n+21. In particular n>=12.
Rhin's published inequality, with height a>t, gives

```
Lambda >= a^(-13.3) > (5n+21)^(-13.3).
```

This contradicts Lambda<3/8^n for n>=40. The entire tail follows from
the exact integer checks

```
3^10*221^133 < 8^400,
226^133 < 8^10*221^133,
```

and the fact that (5n+26)/(5n+21) decreases with n.

For 0<=n<40, only the following finite set can remain:

```
0<=L<=27,
s>=ceil(9L/5),
5s-8L<n-11,
s=0 if L=0.
```

There are 759 triples, 597 with D>0. For every positive-D triple exact
integer comparison gives D>2^(38+s)>J(W). The comparison depends only
on n,L,s, so it covers every W meeting the hypotheses, not a sample of
word orders. The smallest positive scaled D/2^s in this check is
48969049366956820131349, attained at (n,L,s)=(12,0,0). This completes (2)'s
exclusion. `util/contracting_tail_checks.py` at the shared evidence owner regenerates the full finite check.

## Arbitrary interleavings and all 107 short return loops

At (h,U)=(3,-5), the paired loops

```
C: e=(1,3),   v=(1,3),   length 2, sum 4, fixed point 5/7;
J_3: e=(1,4,1), v=(2,1,3), length 3, sum 6, fixed point 29/37
```

are full integer-U loops. The latter passes through (4,-11),(1,-3),
then returns to (3,-5). Both act on [0,29/37] by positive contractions
into itself. Thus every arbitrarily ordered word in C,J_3 meets the
theorem, as does every grouped word C^m J_3^p.

More generally `util/short_return_checks.py` independently enumerates first-return
paired paths of length at most six, exponents e,v in 1..5, |h|<=6 and
|U|<=5000, based at (3,-5). It finds 107 loops. Each has 5s>=9L and
positive fixed point at most 283/269<4. Therefore each map takes [0,4]
into itself. Concatenation preserves both the total inequality and this
interval. The theorem consequently excludes arbitrary concatenations of
all 107 loops, with no bound on total length, ordering or alternation.

No finite catalogue is needed to state the theorem: any additional compatible
loops satisfying the same two coefficient bounds may be inserted too.

Sorting loops cannot justify this result. The words C J_3 and J_3 C have
the same length and total but different numerators in (1):

```
J(C J_3)=227262014442715,
J(J_3 C)=226997535388891.
```

Their affine intercepts are 599/1024 and 581/1024, respectively, so their
difference is 9/512. The interval estimate retains that order dependence
instead of silently commuting the loops.

## Exact remaining limitation

The same elimination has also been proved for three altered prefixes, rather
than transporting the old coefficients unchanged. Their paired paths, all from (3,1) to (-3,-35), are given below and retained in `assets/return_envelopes.json`. The checker verifies every signed edge by the recurrence stated in L2693. The middle, expanding loop and suffix are unchanged.
The complete paired prefixes, with first and second physical words in that order, are:

```text
P0: e=(2, 1, 2, 1, 1, 1, 1, 1, 2, 1, 1, 4, 3, 2)
    v=(1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2)
P1: e=(2, 1, 1, 3, 1, 1, 1, 1, 2, 1, 1, 4, 3, 2)
    v=(2, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2)
P2: e=(2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 2, 2, 1, 1, 3, 2)
    v=(1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2)
P3: e=(2, 1, 2, 1, 1, 1, 2, 1, 2, 2, 1, 1, 1, 1, 1, 2, 6)
    v=(1, 1, 1, 2, 1, 2, 2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 2)
```

For a prefix with map P(Y)=pY+b, write M(Y)=mY+b_m and Z(Y)=zY+b_z, and put

```
c=(b+5)/p=c_num/c_den,       d=b_m-5m.
```

Here c_den is a power of three. The coefficient expression before clearing
its dyadic denominator is

```
8 c_num+c_den*(b_z-1)+c_den*z*d*lambda+c_den*z*beta.
```

Clear the power-of-two denominator, then remove common factors two and three
from the three coefficients. This yields J=A*2^s+B*3^L+C*rho(W), and an exact
identity D(c_den*Y+c_num)=2^(kappa+3n)*u*J, where
kappa=a_0-3-log_2(the cleared dyadic denominator)>=0 and u is supported on {2,3}.
Thus D|J is again equivalent to integer Y. The exact coefficients and finite
checks are:

| Prefix | t_0 | a_0 | A | B | C | finite triples / positive D |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P0 | 23 | 40 | 213629996032 | -1219657095 | 14693280768 | 759 / 597 |
| P1 | 23 | 41 | 387896511488 | -1219657095 | 14693280768 | 428 / 370 |
| P2 | 25 | 42 | 143245380608 | -1219657095 | 14693280768 | 1343 / 947 |
| P3 | 26 | 45 | 6558904632320 | -32930741565 | 396718580736 | 682 / 551 |

For every row, A+B>0 and A+4C<2^(a_0-2), so all the preceding delta bounds
hold. Put K=8t_0+5-5a_0, respectively -11,-16,-5,-12. Any putative closure
has 5s-8L<n+K, hence L<n+K and a<5n+34. The common Rhin tail starts at
n=40, certified by

```
3^10*234^133<8^400,      239^133<8^10*234^133.
```

For n<40 the indicated complete finite triples satisfy
D>2^(a_0-2+s) whenever D>0. Each row therefore excludes every W in the
same tail envelope. The script also independently composes 24 concrete words
for each prefix, including both C J_3 and J_3 C and n up to 32, and verifies
the signed-U path and the full identity. This is a connector-dependent
construction with four proved instances, not a universal connector theorem.

## Unrestricted source gap

The fixed connectors, the location of the one expanding block and the tail
bounds remain hypotheses. No theorem places every admitted ordinary source
in this language, gives its arbitrary connectors comparably small coefficients,
or controls near-neutral contracting tails. At forcing f, the corresponding
physical closure is D*Y_f=f*g. The ordinary unit gate D|J becomes
D/gcd(D,f)|J; the inequality D>J no longer excludes it. This is where
the proof uses the forcing-one integer lattice.

Bounded height alone does not permit sorting or replacing an arbitrary loop
language by a fixed sequence of powers. The two loops above already allow
unbounded alternation within a fixed finite state set. The theorem supplies
one alternative to that unjustified coverage step, but its coefficient envelope
has not been proved for unrestricted sources. No complete half-target supplier,
class coverage, sign separation or multiplier separation follows.


The monotonic-ratio shortcut is false even in the two short-loop alphabet. For n=0, W=C^4 and W=C^4J_3, respectively,

```text
D0=71439920641643989, J0=14611407702104857,
D1=4595008836727721335, J1=940450085099035555,
J1*D0-J0*D1=46131938699129351968752717004800>0.
```

The coefficient envelope above does not use that shortcut. All finite comparisons, ordered-word identities, and prefix derivations run through the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared exact evidence entry point]].
