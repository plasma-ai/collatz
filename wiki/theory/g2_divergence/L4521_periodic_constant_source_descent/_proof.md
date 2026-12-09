---
name: theory/g2_divergence/L4521_periodic_constant_source_descent/_proof
title: "Original-source descent from a periodic negative constant — proof"
desc: "A negative periodic affine constant gives a positive literal source on an exact original congruence; a complete bounded-word reduction proves the guard optimum."
tags: []
sources: []
created: 2026-10-27T01:20:00Z
updated: 2026-12-09T08:21:53Z
---

# Original-source descent from a periodic negative constant — proof

***

This proves [[theory/g2_divergence/L4521_periodic_constant_source_descent/_index|L4521's restricted original-source descent]]
at author standing, with the finite optimum supported by the specified
complete computation.

## Literal entry at one original source

The residue $n\equiv15775\pmod{16384}$ is exactly the shortcut
parity cylinder with word $I\,11011$, where $I=111110110$.
The corresponding ninth iterate and local phase value are

$$
x=T^9(n)=\frac{2187n+2219}{512},\qquad
y=B(x)=\frac{17x-75}{32}
      =\frac{37179n-677}{16384}.
$$

The five-bit lookahead makes $B=x+T(x)+T^2(x)-T^4(x)-T^5(x)$
an integer combination of actual iterates. For $u=10001011110010$,
direct composition gives

$$
T_u(z)=\frac{2187z+21193}{16384}.
$$

Consequently $T_u(17n-10)=y$. Both endpoints are positive integers.
For a shortcut word of length $\ell$ and $a$ odd bits, the formal
identity has the form $T_w(z)=(3^az+c_w)/2^\ell$. Integrality
of this endpoint forces the unique residue of $z$ modulo $2^\ell$
corresponding to the word; induction over its branches proves that
the word is literal. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus the entry $17n-10$ is valid on the entire
named cylinder.

## The periodic constant pays the source coefficient

The signed negative cycle

$$
-10\longmapsto-5\longmapsto-7\longmapsto-10
$$

has word $011$ and affine formula $T_{011}(z)=(9z+10)/8$.
Its inverse fixes $-10$ and multiplies $z+10$ by $8/9$.
Repeating that inverse $r$ times, then taking two additional odd
inverse steps, gives

$$
m_r=\alpha_r n-5,\qquad
\alpha_r=\frac{68}{9}\left(\frac89\right)^r
         =\frac{68\,8^r}{9^{r+1}},
\qquad W_r=11(011)^r u.
$$

The original-source guard is $9^{r+1}\mid n$. Under this guard
write $n=9^{r+1}q$, $q\ge1$. Then
$m_r=68\,8^rq-5$ is a positive integer. The exact word identity
$T_{W_r}(m_r)=y$ and the integer endpoint argument above make all
intermediate steps literal. No negative value is an intermediate
state of this positive source's orbit.

The first $r$ with $\alpha_r<1$ is 18, as

$$
\alpha_{17}=\frac{153122387330596864}{150094635296999121}>1,
\qquad
\alpha_{18}=\frac{1224979098644774912}{1350851717672992089}
             <\frac{91}{100}.
$$

Thus $0<m_{18}<n$ under $3^{38}\mid n$. The word has 70 bits,
45 odd and 25 even. Starting with original endpoint coefficient
$37179/16384$, an inverse even step multiplies the price by two
and an inverse odd step by $2/3$. The peak along this explicit word
is $51/2$, and the final price is $\alpha_{18}$. The required
expensive excursion is retained.

## Conditional H2 consequence

If the entire input tail from $x=T^9(n)$ has unit-gap returns with
depths in $\{2,3\}$ and is divergent, then
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 makes the phase value $y$ the source of a literal divergent orbit with odd runs bounded by five]].
The finite word $W_{18}$ has odd runs at most four and ends with
zero. Its concatenation with that orbit is divergent and has bounded
odd runs, hence is H2. This constructs a smaller positive divergent
H2 integer at the original source, contradicting ordinary leastness.

These are joint hypotheses. H2 by itself supplies neither the initial
parity word, the ternary guard nor the entire restricted return tail.
The argument does not require a common endpoint between the input
$n$ and the output $m$; only $m$ joins the transformed phase orbit.
It does not require finite completion.

## Finite reduction for the sharp uniform guard

Fix this endpoint $y$ and a single inverse word with length $L$ and
odd count $a$. Its source coefficient is

$$
C=\frac{37179}{16384}\frac{2^L}{3^a}.
$$

If its source $Cn+B$ is integral for every positive $n$ in
$n\equiv15775\pmod{16384}$, $n\equiv0\pmod{3^b}$, differences
of consecutive sources force

$$
v_3(C\,16384\,3^b)=b+7-a\ge0.
$$

Hence $a\le b+7$. Also $Cn$ is 3-adically integral on that
progression, so the final constant $B$ must be 3-adically integral.
Starting from $B_0=-677/16384$, inverse steps act by

$$
(C,B)\longmapsto(2C,2B)
\quad\hbox{or}\quad
(2C/3,(2B-1)/3).
$$

Once a factor of three enters the constant's denominator, it can
never leave under these operations. Therefore every intermediate
constant of a uniform word must be dyadic. This necessary condition
does not presume an ordinary positive orbit for the constant.

If $b\le37$, then $a\le44$. A word with $C<1$ and $a\le44$
has at most 24 even bits: the price decreases with each odd bit,
so the largest possible even budget occurs at $a=44$, and direct
integer comparison gives the bound 24.

The shared evidence exhausts this finite dyadic-constant tree. A
state records $(C,B,a,z,w)$, where $z$ counts even steps and $w$
records the inverse choices. Both successors are included when their
budgets allow them and the constant remains dyadic. The only
additional pruning is

$$
C(2/3)^{44-a}\ge1,
$$

which means even using every remaining odd step, with no further
even cost, cannot contract. Intermediate prices are unrestricted.
There are 162915 visited states, no truncation, and no $C<1$ state.
The smallest reached price is $\alpha_{17}$, at constant $-5$.

The retained implementation is
the shared evidence utility
`util/zero_guard_payment.py`; its entry point is the shared
`evidence/main.py`. Incomplete traversal or a changed result is a
failed check. This computation and the finite reduction exclude every
single uniform word for $b\le37$. The explicit $W_{18}$ realizes
$b=38$, proving optimality.

The quantifier is essential. An adaptive union of words selected by
additional ternary digits, a different endpoint or a source not
joining this endpoint is not classified by this finite reduction.

## Controls and positive witnesses

For the $3x-1$ map, the same input/output word identity and source
formula have zero leading residual but constant residual
$-10P_{\rm out}\ne0$, where $P_{\rm out}$ is the word's positive
leading multiplier. The positive signed cycle at 10 is fixed by its
own inverse period. For $5x+1$ the local $B$ phase coefficient is
$-563/32$, incompatible with the proposed positive source slope.
Thus the construction does not exclude either control's behavior.

One positive ordinary witness is

$$
n=9584292936889878871455,\quad
m=8691226704884678000635,\quad
y=21748927435341113681752.
$$

The evidence derives this least positive CRT source and replays it and
the sources obtained by adding $j\,16384\,3^{38}$ for $j=1,2,64$.
It checks every parity and intermediate positive integer, not merely
the rational endpoint equation. These finite witnesses do not assert
an infinite depth-two/three future.
