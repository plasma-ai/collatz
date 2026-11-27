---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/integer_returns
desc: "Exact ordinary return residues and minimum constraints isolate an open all-depth supplier beyond rational calibration."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/integer_returns

The directed problem is to exclude one closed ordinary unit source in
the canonical $R_B$ grammar, especially its remaining missing-43 branch.
The whole cycle statement still also needs the coprime arithmetic,
other return grammars and higher-tuple suppliers. Rational certificates
do not by themselves reach the ordinary exact-zero input.

## One actual forward and backward integer map

Retain the full forcing $c$ in

$$P_a^{(c)}(n)=\frac{3^{a+4}(n+c)+c2^{a+1}}{2^{a+8}}.$$

[[theory/g0_cycles/L8703_ordinary_return_arithmetic/_index|L8703]]
proves that a positive odd integer has at most one ordinary successor:
set $a=v_2(n+c)-1$ and $z=(n+c)/2^{a+1}$, and require
$3^{a+4}z+c\equiv128\pmod{256}$. The successor is then
$(3^{a+4}z+c)/128$. It is congruent to $50c$ modulo 81.

For a closed unit source, every anchor is $131$ modulo 486. At an
anchor $n$, the incoming padding is forced to be
$b=v_3(128n-1)-5$, and the unique possible predecessor is

$$3\,2^{b+1}\frac{128n-1}{3^{b+5}}-1.$$

Further backward continuation requires that predecessor's own incoming
condition. This is a partial integer map; no classification or
termination theorem follows merely from uniqueness.

## Exact prefix progressions

For the broader input class of odd $n\equiv50\pmod{81}$, represent
one prefix by $n=r+Mt$, final value $b+Bt$, $t\geq0$. Begin with
$(r,M,b,B)=(131,162,131,162)$. The coefficient $B/2$ stays odd.
For a next padding $a$, put $p=3^{a+4}$ and $m=2^{a+8}$. Then

$$
t_0=\left(2^{a+7}-2^a-p\frac{b+1}{2}\right)
      (pB/2)^{-1}\pmod m.
$$

The child progression has initial representative $r+Mt_0$, initial
modulus $Mm$, endpoint $P_a(b+Bt_0)$ and endpoint coefficient $Bp$.
Every integer in it realizes the same actual prefix. Equivalently,
solve the full composite equation
$3^\ell n+C\equiv2^e\pmod{2^{e+1}}$ together with
$n\equiv50\pmod{81}$. The direct form gives the durable replay.

With a fixed attained upper bound $U$, a prefix's current value is
bounded above by its increasing affine image of $U$. Consequently
$2^{a+1}$ is bounded by that current value plus one. This proves
that exact finite coverage needs no arbitrary bound on padding.
[[theory/g0_cycles/L8704_finite_return_minima/_index|L8704]] records
the first eight global least representatives and all attaining words.
Its eighth value is $14273775859645982903$; this is a finite result,
not an asymptotic survival estimate.

The proposed bound $n_r\geq256^r$ is false at depth three:
$15530909<16777216$. Uniform growth by a factor of 32 at each new
depth is also false; $n_7/n_6$ is close to $256/81$. The weaker
candidate $n_r\geq128^r$ survives the eight tests but is unproved.
Even divergence of $n_r$ is open. It would exclude infinite ordinary
return trajectories as well as cycles, a stronger conclusion than
the periodic-source requirement. The density of the admissible
progressions gives no bound on their least positive representatives.

## Retain the actual minimum

All eight unrestricted minimizing words begin with a contracting
return. Their starts therefore cannot themselves be minima of a
closed canonical cycle. At such a minimum, L8703 instead requires

$$n\equiv131\pmod{486},\quad v_2(n+1)\geq4,
\quad5\leq v_3(128n-1)\leq7.$$

These are 26 residue classes modulo $16\cdot3^8$. Each prefix must
also satisfy $b+Bt\geq r+Mt$. A contracting prefix imposes an exact
upper bound on the parameter; an expanding prefix with positive
intercept satisfies the inequality automatically. Intersect all these
constraints on the same initial integer rather than lifting separate
edges independently.

The exact four-return minimum in this stronger class is
$6718442632655$, attained by $(3,5,4,0)$ with endpoint
$8736629850311$. L8704 retains its exhaustive finite cover. There is
no certified deeper minimum or uniform lower bound. The open statement
[[theory/g0_cycles/L8705_minimum_return_survival/_index|L8705]] asks
whether any fixed ordinary start can satisfy these constraints for
arbitrarily many returns. It is not classified as a strictly weaker
keystone against the whole positive cycle problem.

Fixed-block decrease does not repair the gap. For every prescribed
finite length, the word consisting entirely of padding three has
ordinary integer realizations: its composite odd-output congruence
is a class modulo a power of two and can be joined to
$n\equiv50\pmod{81}$ by CRT. Every such return strictly increases,
since $P_3(n)=(2187n+2203)/2048>n$. One actual four-return prefix is

$$
820124932142543,\ 875787708298703,\ 935228377953743,
\ 998703350871503,\ 1066486439626943.
$$

Every intervening physical row is a positive odd unit integer row.
This refutes decrease or a hole within a fixed number of returns on
all ordinary prefixes. It leaves global minimum, height-dependent and
closure-dependent restrictions open.

## Forcing controls and next input

A bounded exact graph test covers all possible canonical anchors
$0<n\leq10000c$, for odd $1\leq c\leq1000$ coprime to three.
Across 6497389 legal vertices, its only primitive-forcing cycles of
odd canonical period lying wholly within that bound are the fixed
returns $(c,n,a)=(175,83,0),(269,247,1),(295,737,2)$.
Primitivity here means $\gcd(c,n_0,\ldots,n_{r-1})=1$.
All three have normalized minimum below five; none is the directed
minimum-above-five missing-43 source. Cycles leaving the height bound
and larger forcings are outside the test. In particular the forcing-175
source survives indefinitely, precluding a forcing-independent
extrapolation of a unit survival bound.

The missing link is all-depth control of the least representatives
under both incoming valuations and actual prefix minimum inequalities,
or a different well-founded restriction on that same integer map.
Finite residue density and arbitrarily longer tables do not supply it.
The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/coupled_segments|matched congruence construction]] remains a
separate tested repair aimed at cyclic closure. Both routes retain
ordinary integrality, the same physical source and full forcing;
neither is a proof of L526.
