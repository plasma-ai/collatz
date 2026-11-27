---
name: theory/g1_tower/L10778_repunit_clock_selection/_proof
desc: |
  Exact partial prime-power repunit interface, one coefficient across the admitted clock interval, and the separate full decoder.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10778_repunit_clock_selection/_proof

***

All valuations are exact prime valuations. Set $T=H_0+s_1$ with
$s_1=(-1)^{e+1}$. Elementary lifting from $2^2-1=3$ gives

$$k=v_3(T)=1+v_3(e),\qquad 3^k\le3e.$$

Thus $C=T/3^k$ is positive, odd and prime to three. Let $du>k$ and
$M_u=3^{du-k}$. With $F_v=2vH-sH_0+s_2$ and $s_2=ss_1$, expansion gives

$$TF_v=s+H(2vT-s). \tag{1}$$

If $v\ge1$ and $M_u\mid F_v$, then $z_2=F_v/M_u$ and $z=Cz_2$ are
positive odd integers. Equation (1) is the stated identity for $Yz$;
$2vT-s$ is odd, so $v_2(Yz-s)=2e$ exactly. Conversely, a product
$z=Cz_2$ with $z_2>0$ satisfying that exact bit has this form with integer
$v$. A negative $v$ makes $F_v<0$. At $v=0$, the positive case is
impossible by sign; the negative case would require three to divide both
$H_0+s_1$ and $H_0-s_1$. Hence $v\ge1$ is necessary.

Taking a smaller repunit cut $3^j$, $1\le j\le k$, changes the separate
factors but not their product:

$$\frac{T}{3^j}\frac{F_v}{3^{du-j}}=\frac{TF_v}{3^{du}}.$$

The full cut weakens the divisibility modulus most. It contains every
smaller-cut construction and introduces no fractional edge: every cycle
edge still has multiplier $3^d$. Its additional structural condition is
$C\mid z$, so it is only a sufficient subclass of the unrestricted target.

## Bank and numerator interval

Modulo $B=Q-A$, $Y\equiv A^u$ and $H$ is a unit. Equation (1) therefore
makes $A^u z\equiv s\pmod B$ equivalent to $2vT\equiv s\pmod B$.
When it holds, the one-run seed $U=(h^{u-1},h+2e)$ has positive odd
integer source and endpoint

$$m(u)=\frac{A^u z-s}{B},\qquad n=\frac{2vT-s}{B}. \tag{2}$$

Every prefix before the last has bank
$(Q^j A^{u-j}z-s)/B$, an integer because $Q\equiv A\pmod B$.
These banks are positive and odd; the first $u-1$ exact valuations are
$h$, and (1) makes the last $h+2e$. The endpoint $n$ is prime to three
since $Bn\equiv-s\pmod3$. Unit status of the initial source is guaranteed
when the whole cycle closes, not inferred merely from its bank congruence.

Impose the signed clock window

$$Q^u<X\le(Q+1)^u\quad(s=1),\qquad
(Q-1)^u\le X<Q^u\quad(s=-1). \tag{3}$$

A full partner's numerator extrema give
$z\le Z=(H-1)Q^{u-1}(Q+AH)/|X^2-Y^2|$ by
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]].
This is a necessary upper-size filter; it is not numerator realizability.
Substitute $z=TF_v/Y$ and $(H-1)/T=H_0-s_1$. Writing $R_u=X/Y$ yields

$$z\le Z\quad\Longleftrightarrow\quad
v\le V(u):=\frac{(H_0-s_1)(1+AH/Q)/|R_u^2-1|+sH_0-s_2}{2H}. \tag{4}$$

No approximation enters (4). $R_u$ strictly decreases with $u$, so $V$
increases on the native interval and decreases on the negative interval.
The native interval is finite for $Q>A$; the negative one is finite for
$Q-1>A$. Intersect it with $du>k$ and $u\ge1$ to obtain $I=[a,b]$.

## One coefficient on the entire admitted interval

Divisibility specifies

$$v_u=(sH_0-s_2)(2H)^{-1}\pmod{M_u},\qquad0<v_u<M_u. \tag{5}$$

The residue is nonzero modulo three: $H_0\equiv-s_1\pmod3$.
The moduli are nested, so their least positive residues are nondecreasing.
Assume $\max_I V<M_a$. Any positive $v\le V(u)$ satisfying divisibility
must equal $v_u$ and be less than $M_a$. Put $v_0=v_a$. If $v_u\ne v_0$,
the first new base-three digit makes $v_u\ge M_a$, a contradiction.
Precisely the clocks

$$a\le u\le b_0:=\min\left(b,
\left\lfloor\frac{v_3(F_{v_0})+k}{d}\right\rfloor\right) \tag{6}$$

have $v_u=v_0$. Bank congruence is fixed on this segment. The native size
filter becomes easier as $u$ increases, so admission is a suffix; in
particular it occurs somewhere exactly when it occurs at $b_0$. Negative
size admission is a prefix, hence an interval. If the optional individual
least-factor condition $F_{v_0}/M_u<H_0$ is added, it becomes easier as
$u$ increases: native admission remains a suffix and negative admission
remains an interval. None of these assertions permits checking the full
word decoder only at an interval endpoint.

## Uniform cap and least factor at large depth

Suppose $d\ge\max(256,2h)$. The clock estimates in
[[theory/g1_tower/L10773_equal_clock_small_inverse/_proof|L10773's proof]]
use only (3), and give $u>d^2$. When a positive $z\le Z$ is imposed, the
same proof gives

$$\frac zH<\frac1{Q2^{(h-1/2)(u-1)}}. \tag{7}$$

Thus these estimates are available before a partner is decoded. The
signed clock also gives

$$\frac{du}{4}<e<du,\quad H<Y,\quad
\frac YH\le A^u2^{u/2}. \tag{8}$$

For the lower bound on $e$ use $Q-1>2^d$ and $h\le d/2$; for its upper
bound use $Q+1\le4^d$. The last bound is immediate natively and uses
$Q/(Q-1)<\sqrt2$ negatively. In particular $e>256$ and $u<4e/d$.

For $\delta_u=|R_u-1|$,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], as specialized
in L10773, gives $\delta_u>1/[1080(du)^{14}]$. Since $A<Q$,
$(H_0+1)(1+H_0^2)<2H_0^3$ and $|R_u^2-1|>\delta_u$, (4) implies

$$V(u)<H_0/\delta_u+1<1081H_0(4e)^{14}.$$

On the other hand $M_a=Y_a/3^k>H_0^2/(3e)$. The exact integer anchors

$$3\cdot1081\cdot4^{14}<2^{40},\qquad
2^{256}>2^{40}256^{15},\qquad2\cdot256^{15}>257^{15}$$

and the decreasing ratio $(1+1/e)^{15}$ give
$2^e>2^{40}e^{15}$ for every integer $e\ge256$. Consequently
$\max_I V<M_a$ uniformly over the complete interval.

Finally $C\ge(H_0-1)/3^k$. From (7),

$$\frac{z_2}{H_0}
 <\frac{2\cdot3^k}{Q2^{(h-1/2)(u-1)}}
 \le\frac{6du}{Q2^{(u-1)/2}}<1.$$

Here $3^k\le3e<3du$, $Q>6d$ for $d\ge3$, and
$2^{(u-1)/2}>u$ for $u\ge7$. The latter tails follow from
$3^3>6\cdot3$, $2^6>7^2$ and $2\cdot7^2>8^2$ by monotone successive
ratios. Thus a lifted second factor matters at small depths but cannot
avoid the large-depth size filter.

## Full decoder and first drop

On an admitted constant-coefficient segment, (2) fixes $n$ independently
of $u$. Follow the deterministic odd map from $n$. A length-$u$ partner
exists exactly when all its exact valuations $K_j$ satisfy $K_j\ge h$,
its total excess $\sum_{j<u}(K_j-h)$ is $2e$, and its endpoint is $m(u)$.
Together with the already integral seed this proves full closure and all
natural-unit conditions. A below-floor letter or excess greater than $2e$
excludes every longer prefix; otherwise each admitted terminal length
still needs both endpoint tests. This is an exact joint implementation of
the full decoder, not a weakening to boundary integrality.

Initially $Bn+s=2v_0T$ has valuation $a_0=1+v_2(v_0)$. If its valuation
exceeds $h$, the next exact letter is $h$ and the transformed bank is
multiplied by $Q/A$, reducing the valuation by $h$. If it is below $h$,
the next letter has that smaller valuation. At equality it is above $h$,
because two odd terms add after division by $2^h$. Thus if $a_0$ is not
a multiple of $h$, the first non-$h$ letter is below the floor. If
$a_0=hr$, the first $r-1$ letters equal $h$ and the $r$th exceeds $h$.
A successful partner has positive total excess, so necessarily

$$1+v_2(v_0)=hr,\qquad1\le r\le u.$$

This condition leaves all later letters and the final return unresolved.
The common starting bank is local to fixed repunit data; it supplies no
compatible infinite orbit across different family members.

For $Q=5^d$, replace $3^k$ by the full five-power in $H_0+s_1$ whenever
such a sign exists. The algebra, finite-interval reduction, bank identities
and decoder are unchanged. No three-specific numerical separation is
asserted for five. The controls $Q=9,s=-1,h=1,e=1,u=1$ and
$Q=5,s=1,h=1,e=2,u=3$ give respectively words $(3,3)$ and
$(1,1,5,1,1,5)$. The first has $k=1$ not divisible by $d=2$; both have
$z_2>H_0$. They disprove necessity of whole-depth cuts and least individual
factors at all depths, without constructing any native unbounded family.
