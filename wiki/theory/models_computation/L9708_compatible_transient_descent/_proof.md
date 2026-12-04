---
name: theory/models_computation/L9708_compatible_transient_descent/_proof
title: "L9708 proof"
desc: "Explicit mixed-word bridges recur with balanced counts and a bounded production envelope, extending a conditional ordinary 12/123 language."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# L9708 proof

***

## States and exact bridges

We use the $r=3$ paired construction of
[[theory/models_computation/L9707_three_block_grouped_descent/_index|L9707 for the A-six and B rows, their height bounds and ordinary endpoint recovery]].
Put

$$
H(x)=\frac{9213x+4201}{9928},\qquad
G_+(x)=\frac{3071x+8571}{19856},\qquad
G_-(x)=\frac{6142x-503}{3723}.
$$

Let $R=BBAABBBABBBBAAA$, $S=BBBABABBB$ and
$V=BBBABABBAAAAABABA$. The following positive exponent words are
specified completely; commas separate exponents:

```text
U = (1,1,2,1,2,4,2,1,2,1,2,1,2,1,1,2,1,1,1,4,
     2,3,4,1,3,2,1,2,1,2,1,1,2,3,2,2,1,2,1,2)
W = (2,1,2,2,4,2,3,1,1,1,1,3,5,1,1,1,2,3,1,1,4,1,3,3,1,3)
Z = (2,1,2,2,4,2,3,1,1,1,1,3,5,1,1,1,2,3,1,1,4,1,
     3,1,1,1,1,1,2,1,1,1,1,1,1,1,2,1,4,2,3,4,1,2)
J = (2,2,2,1,1,3,2,2,3,1,1,3,2,1,1,3,4,4,1,3,1,3)
T = (1,1,2,1,2,1,2,2,1,2,1,2)
```

Direct affine composition gives the following table. A row means
$F_tH_{\rm in}=H_{\rm out}F_s$ identically, not just at one cut.

| Initial state | Source $s$ | Target $t$ | Final state | Source type | Target type |
|---|---|---|---|---|---|
| $H$ | $A^6$ | $T$ | $H$ | $(12,18)$ | $(12,18)$ |
| $H$ | $B$ | $222$ | $H$ | $(3,6)$ | $(3,6)$ |
| $G_+$ | $R$ | $U$ | $H$ | $(39,72)$ | $(40,71)$ |
| $H$ | $AAB$ | $11213$ | $G_-$ | $(7,12)$ | $(5,8)$ |
| $G_-$ | $S$ | $W$ | $G_+$ | $(25,48)$ | $(26,53)$ |
| $G_-$ | $V$ | $Z$ | $H$ | $(42,75)$ | $(44,79)$ |
| $H$ | $E_0=BAB^6$ | $J$ | $G_+$ | $(23,45)$ | $(22,46)$ |

The shared evidence computes each row from the single-step map and also
reconstructs its target by unique numerator peeling. If
$N=\sum_{j=0}^{n-1}3^{n-1-j}2^{a_1+\cdots+a_j}$, successive
positive exponents are forced by $v_2(N-3^{n-1})$, then replacing
$N$ by $(N-3^{n-1})/2^{a_1}$. The final exponent is forced by
the declared total $E$. Failure of positivity or the final numerator
test would reject a row. The retained words pass.

Thus $L=RAABS$ returns $G_+$ to itself with target $U11213W$;
both have type $(71,132)$. This is a recurring state path.
It is distinct from the pure-B state ladders whose slopes change.
For every $k\geq0$,

$$
P_k=E_0L^kR\ \longmapsto\ J(U11213W)^kU
$$

returns H to H with type $(62+71k,117+132k)$.
The other H return is

$$
Q=BAABV\ \longmapsto\ 22211213Z,
$$

of type $(52,93)$. P has $7+10k$ A's and $16+17k$ B's;
Q has 11 A's and 10 B's. These modules allow incompatible A-run
lengths, beyond a common A-six grouping.

## Every production, for every loop count

The actual ordinary B-input congruence is
$X\equiv139\pmod{1024}$, so $X\geq139$.
Both new modules begin with B, whose source production
$C(X)=(9X+5)/2$ is part of the source complete maximum.
Charge every target production of that module to this one production.

For an affine starting state $(a,b)$, each target exponent $e$ contributes
the unhalved form $(3a,3b+1)$ and changes the state to
$(3a/2^e,(3b+1)/2^e)$. This recurrence enumerates all productions.
Write $\mathcal P(t,G)$ for that finite list of affine forms.

The source L has slope $3^{71}/2^{132}<1$ and fixed point

$$
c_L=\frac{3839529552175783090233935611062508237703}
{5444510361268500435689189772192333125749}>0.
$$

Every input to a repeated L or to the final R lies between
$F_{E_0}(X)$ and $c_L$. Every production form has positive slope.
Consequently a complete envelope for all $k$ consists of

$$
\mathcal P(J,H),\quad
\{p\circ F_{E_0}:p\in\mathcal P(U11213W,G_+)\cup
\mathcal P(U,G_+)\},
$$

together with the constants $p(c_L)$ for that same union.
There are 133 affine forms and 111 constants. Exact rational comparison
using the displayed recurrence gives

$$
\max(\hbox{affine slopes})=\frac{27639}{9928}<\frac92,
\qquad
\min_{\text{all envelope terms}}(C(139)-\text{term}(139))
=\frac{296304}{1241}>0.
$$

Constants are evaluated as constants in that formula. Since $C$ has
larger slope than every term, all comparisons remain strict for
$X\geq139$. The contraction interval proves coverage of every
$k\geq0$; a finite list of tested loop counts would not suffice.

For Q, the 52 forms of $\mathcal P(22211213Z,H)$ satisfy

$$
\max(\hbox{slopes})=\frac{60446493}{20332544}<\frac92,
\qquad
\min(C(139)-\text{term}(139))
=\frac{1088343474362659686844323}{366278550327576856887296}>0.
$$

The largest intersection with $C$ occurs at

$$
\frac{99990616738766298393800616499}
{722920388105424572039584249}<139.
$$

Thus the ordinary bound 139 is material. These finite rational comparisons
are reproduced from the words by the evidence, not read from cached maxima.

For an A-six module, L9707 bounds its complete height by
$\max\{(6/a)(H(x)+5)-28,4H(x)\}<C(x)$ with $a=(9/8)^3$
and $x$ its ending source cut. In a cyclic parse that cut begins the
following source macro, so $C(x)$ is part of the full source height.
The B row has maximum $3H(x)+1<C(x)$ at its own input.
Together these charges cover every production of every module.

## Positive ordinary closure

Every module returns to H with its own type preserved. A cyclic parse
therefore yields a positive closed rational target of the full type
$(n,E)$. Positivity follows from $H(x)>0$ and positive target words.
The cut denominator divides $9928=8\cdot1241$ by the affine formula
and divides $D$ by target closure. Hence $\gcd(D,1241)=1$ suffices.
The exact condition at one parsed ordinary source cut is
$x\equiv1141\pmod{1241}$; the factor eight already divides
$9213x+4201$ when $x\equiv11\pmod{16}$.
The endpoint argument in L9707 gives all exact native valuations.
Preservation of $E<2n$ makes the target nonterminal.

This proves counts, positive ordinary closure and full-height decrease
simultaneously under the stated parse and gate. A globally least-height
ordinary countercycle cannot meet these hypotheses. It does not prove
that every ordinary source meets them.

## Controls and unresolved hypotheses

Deleting the initial B from the P entry violates the local height claim,
even for an exact ordinary finite path. The source and target initial
labels can be

```text
x = 8279100950662112073267954804679565435
y = 7682852241987312503124261443947707127
M_source = 41912948562726942370919021198690300020
M_target = 51859252633414359396088764746647023112
```

Every intermediate label is positive odd integral with its exact valuation;
the endpoints satisfy $y_{\rm end}=H(x_{\rm end})$. Neither path closes.
This is a local-height counterexample, not an ordinary cycle. Buffered
CRT windows for $k=0,1,3$ have strict full-height decrease and likewise
are finite paths. Coefficient-five analogues fail the new identities.
The signed A-cycle maps to the negative T-cycle and is not excluded.

Let $W_b=(A^{30}P_0)^6A^6B^b$. At $b=4$ its type is
$(756,1284)$, its A-run gcd is one, $13\mid D$ and
$\gcd(D,1241)=1$. Its rational fixed source is integral at 13,
but the uniform $(37x+3)/26$ target has denominator divisible by 13.
Thus this conditional language repairs a genuine earlier gate test.
At $b=0$ its type is $(744,1260)$ and $1241\mid D$.
The rational source denominator is coprime to 1241, whereas $H(x)$
has denominator divisible by both 17 and 73. Local integrality at those
primes cannot replace global ordinary closure. These rational fixtures
do not settle the gate on an actual ordinary source.
