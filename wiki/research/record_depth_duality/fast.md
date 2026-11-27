---
name: research/record_depth_duality/fast
desc: |
  The coefficient-three record-rate gap: parity tails do not control
  one fixed start, and local residue or rational-pole drift potentials
  encounter explicit native reset families.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T18:57:20Z
---

# research/record_depth_duality/fast

***

For the constant $C$ in the
[[research/record_depth_duality/_index|complete record-depth sketch]],
FAST requires that no divergent orbit have
$\liminf_i\log_2 R_i/\tau_i\ge1/C$. This is a separate open
arithmetic input; a generic backward language estimate does not supply it.

## Where three is used

Distinctness of the values on a divergent positive integer orbit gives
the same harmonic correction bound as on a sub-record path. Consequently

$$
\log_2(x_m/x_0)=K_m\log_2 3-m+O(\log(m+1)).
$$

The stated record rate forces asymptotic lower odd density at least
$p_C=(1+1/C)/\log_2 3$. If $p_C>1$ this rate is already impossible;
otherwise $p_C>1/2$. Binary parity words in the corresponding upper
tail occupy an exponentially small fraction of their full period $2^m$.
The parity bijection can be proved by induction: a length-$m$ cylinder
splits into its two lifts modulo $2^{m+1}$, and their $m$th iterates
differ by an odd number, giving the two next parities.

The distinction $3<4$ is exactly $1/\log_2 3>1/2$ here. For $a=5$,
$1/\log_2 5<1/2$, and odd density $1/2$ already corresponds to positive
pure growth $(\log_2 5)/2-1$. This identifies where a completed forward
argument must distinguish five; it does not claim that a positive integer
orbit realizes that density forever.

To include the liminf boundary, choose $0<r<1/C$. One sufficient missing
input is a bound with fixed $A,B,\eta>0$ of the form

$$
\#\{1\le x\le X:\ T^m(x)\text{ is a strict record and }
\log_2(T^m(x)/x)\ge rm\}
\le A X m^B2^{-\eta m}
$$

uniformly in positive integers $m,X$. For a fixed initial integer $x_0$,
take $X=x_0$ and let the record times grow; the right side eventually
falls below one. Full-period density does not prove this estimate in the
original short interval. A weaker pointwise supplier might suffice, but
none is established here.

## Failed uniform local potentials

A bounded function of $x\bmod2^d$ cannot cancel the growth at
$x=2^{d+1}k-1$: both $x$ and $T(x)$ are $-1\bmod2^d$, and
$T(x)/x>3/2$. Thus such a correction cannot give uniformly smaller
one-step upper drift than $\log_2(3/2)$.

Adding $b(x)=v_2(x+1)$ as an unbounded credit also fails as a uniform
small-drift potential. Along $x=2^B-1$, consecutive odd steps reduce
$b$ by one while size grows by more than $3/2$, so a drift allowance
$\epsilon<\log_2(3/2)$ requires coefficient
$\alpha\ge\log_2(3/2)-\epsilon>0$ in
$\log_2 x+\alpha b(x)$. But for odd $B$,

$$
x=(2^{B+2}-5)/3\longrightarrow 2(2^B-1)\longrightarrow 2^B-1
$$

is native, $b(x)=1$, the terminal depth is $B$, and the size ratio
tends to $3/4$. Its positive-credit jump is unbounded in two steps.

[[theory/models_computation/L7953_pole_height_obstruction/_index|L7953]]
proves that adding any finite set of rational poles still leaves a fixed
native reset untracked. It also analyzes the all-pole replacement

$$
H_\beta(x)=\sup_{\substack{k\ge0,\ 1\le b\le M3^k\\
3\nmid b\text{ if }k>0}}
\bigl(v_2(3^k x+b)-\beta k\log_2 3\bigr).
$$

For $\beta<1$ this is infinite at every positive integer; at $\beta=1$
it is exactly $\log_2(x+M)$; for $\beta>1$ its positive-credit
potential still has unbounded fixed-length reset drift. A finite search
over denominators must not be mistaken for the infinite supremum.

Restricting a finite rational-pole potential to all consecutive record
excursions still fails by
[[theory/models_computation/L7962_first_record_pole_resets/_index|L7962]].
For any finite pole set containing $-1$, choose a missing predecessor pole
$-2^k$. The literal excursion from $2^k(2^B-1)$ reaches its first new
record at $3^\ell2^{B-\ell}-1$, where $\ell$ is least with
$(3/2)^\ell>2^k$. Its length $k+\ell$ is fixed while its positive
pole-credit gain is unbounded. The simplest instance is $126,63,95,143$.

These families vary the initial integer. They do not refute FAST or an
eventual condition on one prescribed divergent orbit. A repair must prove
the compatibility of successive excursions or justify an exceptional-class
restriction on that orbit. No coefficient-three supplier is established,
so the complete sketch retains GAP F alongside the backward GAP D.

## Whole-prefix poles do not price a fast record

For a length-$m$ word with $k$ odd inputs write
$T^m(x)=(3^kx+A_w)/2^m$. In the expanding case, $Q=3^k-2^m>0$,
its periodic pole is $-A_w/Q$. Pricing agreement with that entire prefix
only recovers

$$
Qx+A_w=2^m(T^m(x)-x),\qquad x\ge(2^m-A_w)/Q.
$$

The lower bound can be vacuous at a strict record. The literal path
$27,41,62,31,47,71$ has $m=5$, $k=4$, $A_w=85$, $Q=49$, and
$(32-85)/49<0$. Repeated short blocks can supply stronger precision at
one fixed pole, but a general fast word does not provide that repetition
or price switches to a new pole at every record. This rules out the
proposed identity-based charge, not FAST itself.

## Expanding-block repairs and conditional inputs

The [[research/record_depth_duality/fixed_blocks|fixed-count block analysis]]
tests $F(5,4)$ as an expanding forward lifetime instance. Its full real
offset set is $[65/49,130/49]$, so its projection modulo one is the
whole circle. The same-symbol real/2-adic identity remains exact, but
real confinement alone supplies no exclusion. Restricting periodic-pole
credits to this same block family also fails as a uniform local drift:
[[theory/models_computation/L7958_restricted_periodic_pole_resets/_index|L7958]]
constructs an allowed one-block reset with unbounded credit gain.
These are failures of the named suppliers, not refutations of FAST.

[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Rozier's Lower Bound Hypothesis]]
is an explicit sufficient but open input. In the shortcut convention it
asserts a constant $C_R$ such that an initial integer with $k$ odd
inputs among its first $m$ terms satisfies

$$
x_0\ge m^{-C_R}2^{(1-H(k/m))m}.
$$

For a literal plus-three path, the harmonic correction gives
$k/m\ge\gamma-O(\log m/m)$, with $\gamma=1/\log_2 3>1/2$.
Since entropy decreases above one half, LBH and $x_0<y$ imply

$$
\log_2y\ge(1-H(\gamma))m-O(\log m).
$$

Thus LBH would give the logarithmic depth bound with every
$C>1/(1-H(\gamma))$, approximately 19.98. For the harmonic outer
language, the full-suffix guard also gives $x_0\le\operatorname{poly}(m)y$,
which absorbs into the same logarithmic error. At record times on one
fixed divergent orbit the very same LBH lower bound would force that
fixed $x_0$ to grow exponentially. LBH therefore already supplies
boundedness; invoking it does not close a weaker arithmetic supplier.

The corresponding blanket LBH is false for $3x-1$: the cycle with
start five has periodic word $110$, and its fixed start cannot satisfy
an exponential lower bound with entropy deficit $1-H(2/3)>0$.
This control preserves the difference between an open positive-integer
input and sign-independent symbolic calculations. For multiplier five
the critical density is below one half, so the upper tail contains the
central binomial mass; $1-H(p)$ itself never becomes negative.
