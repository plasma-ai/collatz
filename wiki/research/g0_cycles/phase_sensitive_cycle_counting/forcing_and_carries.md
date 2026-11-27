---
name: research/g0_cycles/phase_sensitive_cycle_counting/forcing_and_carries
desc: "Literal unit forcing, a general decorated denominator family, and the height restriction that separates that family without yet proving cycle exclusion."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/forcing_and_carries

***

## Exact carry extinction

For the cyclic word \(w\), set
\((Lz)_i=2z_{i+1}-3^{w_i}z_i\). Its rational cycle satisfies \(Lx=w\).
Let \(a_i^{(h)}\) be the least residue of \(x_i\) modulo \(2^h\).
[[theory/g0_cycles/L1142_shortcut_carry_automaton/_index|L1142]] proves

\[
c^{(0)}=w,\qquad
c_i^{(h+1)}
=\frac{c_i^{(h)}+3^{w_i}[c_i^{(h)}]_2
-2[c_{i+1}^{(h)}]_2}{2},\qquad
c^{(h)}=\frac{w-La^{(h)}}{2^h}.
\]

Even sites have alphabet \(\{-1,0\}\), odd sites \(\{-1,0,1,2\}\).
The carry parity reads the next bit of the rational coordinate.
Extinction at level \(h\) holds exactly when every coordinate is an
integer in \([0,2^h)\). This gives closure, not a bound excluding it.
The question left by
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/_index|binary carry extinction]]
is an integer-specific restriction strong enough to prevent all
nontrivial primitive extinctions.

## A general arbitrary-forcing obstruction

Choose a base gap word \(e_0,\ldots,e_{b-1}\) with positive gaps,
sum \(a\), final gap at least two, and \(X=2^a>Y=3^b\).
Let \(c\) be its shortcut numerator. For coprime \(p,s\ge2\), set
\(d=2ps\), \(F_j=X^j-Y^j\), and

\[
\beta_{2j}=1_{p\mid j},\qquad \beta_{2j+1}=1_{s\mid j}.
\]

In base block \(j\), change only its final gap by
\(\beta_{j+1}-\beta_j\), cyclically. The resulting word \(W\) has
\(N=ad,K=bd\), is primitive for every permitted base, and satisfies

\[
\frac{\rho(W)}{F_d}
=\frac c2\left(
\frac1{X-Y}+\frac{Y^{2p-1}}{F_{2p}}
+\frac{XY^{2s-2}}{F_{2s}}\right).                  \tag{DF}
\]

[[theory/g0_cycles/L1143_decorated_denominator_family/_proof|L1143 proves
the construction, primitivity, and nonintegrality]]. For the reduced
denominator \(q_W\) and \(L=\operatorname{lcm}(F_{2p},F_{2s})\),

\[
1<q_W\mid L,\qquad
\frac{F_{2p}}{F_2}\mid c q_W,\qquad
G=F_d/L\mid\rho(W),\qquad
G>X^{d-2p-2s}.
\]

The rational coordinates remain bounded by a constant depending only
on the base. Multiplying by \(q_W\) gives an actual integer orbit for
the odd branch \((3x+q_W)/2\). Its binary height is at most
\(2a(p+s)+O_{\rm base}(1)\). For \(p=r,s=r+1\), \(K=2br(r+1)\);
the base \((a,b)=(5,3)\) gives \(K=6r(r+1)\) and height \(O(r)\).
Hence a positive linear extinction-height lower bound cannot hold
uniformly in arbitrary positive forcing.

This does not refute a restriction that uses forcing exactly \(+1\).
In particular, a large divisor \(G\mid\rho\) is not the full zero fiber.
The evidence includes all 820 small-base parameter checks in its stated
domain and sample bases \((5,3),(8,5),(65,41),(485,306)\).
The universal result rests on the proof, not the samples.

## A height condition the family lacks

Let \(B\) be the [integer return window](integer_windows.md), and let a
positive rational word have reduced value \(X_0/q\), \(q>1\).
If its canonical residue \(r\) modulo \(2^N\) lies in \([0,B)\),
then

\[
qB>2^N.                                           \tag{QD}
\]

Indeed \(qr-X_0\) is a nonzero multiple of \(2^N\) whose absolute
value is less than \(qB\). For an actual start \(a<B\),
\(q=D/\gcd(D,T^N(a)-a)\).

In DF, suppose \(a/b\le5/3\), \(p=r,s=r+1\), \(r\ge4\).
Then \(B\le2^{N-K+a}\), \(q_W<2^{2a(p+s)}\), and
\(K=2br(r+1)\ge a(4r+3)\). Thus \(q_WB<2^N\).
[[theory/g0_cycles/L1148_compact_return_window/_index|No phase of this
whole family enters the canonical integer height window]].
This is a usable restriction at literal unit forcing, including
arbitrarily close base slopes in the stated band.

The restriction is still short of closure. The actual path from 171
has word \(110101010010111110101101110\), type \((27,17)\), endpoint
175, and maximum 386, all below \(B=26018\).
Its numerator is \(1405134527\), with full denominator \(5077565\).
It survives QD and the bounded-path test without closing.
The L1149 collision witness likewise consists entirely of
full-denominator words, so QD cannot repair that collision estimate.

## The dyadic and triadic tails are not independent

For \(M=2^N,Y=3^K\), define
\(r=[-\rho Y^{-1}]_M\) and \(s=[\rho M^{-1}]_Y\).
[[theory/g0_cycles/L1147_two_adic_tail_identity/_index|L1147]] proves, for
every word with \(K\ge1\), regardless of the sign of \(M-Y\),

\[
\rho=Ms-Yr,\qquad
\frac{x-r}{M}=\frac{x-s}{Y}=\frac{s-r}{M-Y}.
\]

One proof follows the negative integer \(r-M\) through the prescribed
word: the negative cone is invariant for literal forcing \(+1\).
The equality is a dependence identity valid for rational closures;
it does not add a second independent integrality obstruction.
The negative-cone argument also holds for unit forcing with multiplier
five, and fails for sufficiently large positive forcing in the
multiplier-three map. This distinction alone does not prove L526.

## Signed and multiplier controls

For odd multiplier \(m>2\) and odd forcing \(c\), the algebraic
numerator identities use \(c\rho_m\) and \(2^N-m^K\).
Cancelling \(c\) modulo a conductor factor requires that \(c\) be a
unit there. The finite phase coefficient values must be recomputed.
The compact band \(R=\lfloor(3/2)^K\rfloor-1\) specifically uses
\(m=3,c=+1,D>0\) and positive integer starts.

For the literal controls use the absolute height window

\[
B=\left\lfloor
\frac{|c|\,2^{N-K}(m^K-2^K)}
{(m-2)|2^N-m^K|}
\right\rfloor+1.
\]

Every cycle state is replayed and lies in that window:

| Map and cycle | \((N,K)\) | \(B\) | Replayed cycle starts |
| --- | --- | ---: | ---: |
| \(3x+1\), through 1 | (2,1) | 3 | 2 |
| \(3x-1\), through 5 | (3,2) | 11 | 3 |
| \(3x-1\), through 17 | (11,7) | 238 | 11 |
| \(5x+1\), through 13 and 17 | (7,3) | 209 | 14 |
| \(3x+1\), through \(-17\) | (11,7) | 238 | 11 |

The positive \(5x+1\) cycle through 13 reaches 208, below the required
\(B=209\). These zero fibers survive the exact transfers. No failed
or open estimate is asserted as a uniform bound across these maps.
