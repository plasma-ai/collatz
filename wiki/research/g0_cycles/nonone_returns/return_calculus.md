---
name: research/g0_cycles/nonone_returns/return_calculus
desc: "Exact non-one event domains and source-cut updates, with the unbounded W family and the ordinary-prefix first test."
tags: []
sources: []
created: 2026-10-28T00:32:22Z
updated: 2026-10-28T00:32:22Z
---

# research/g0_cycles/nonone_returns/return_calculus

***

This is the local recurrence used by the
[[research/g0_cycles/nonone_returns/_index|ordinary cyclic selection sketch]].
The identities below are author-derived. They determine an actual return
from an actual source, but do not prove that a complete cyclic target exists.

## Exact event and internal source cut

For a positive odd integer target $Y$, put

$$
\ell=v_2(Y+1),\qquad o=(Y+1)/2^\ell,\qquad
e=1+v_2(3^\ell o-1),\qquad a=\ell-1+e.
$$

There are precisely $\ell-1$ target ones before the next exponent
$e\ge2$. Iterating $F_1(Y)+1=3(Y+1)/2$ proves that the complete
chunk and endpoint are

$$
v=(1^{\ell-1},e),\qquad
Y'=\frac{3^\ell(Y+1)-2^\ell}{2^a}.
$$

The exact domain, including both valuations, is

$$
Y+1\equiv2^\ell3^{-\ell}(1+2^{e-1})\pmod {2^{\ell+e}}.
$$

The same formulas apply to a positive rational target with odd numerator
and denominator; congruence is in the ring of rationals with odd
denominator. At a chart $Y=pw+b$, impose the domain on the actual
$pw+b+1$. A congruence on the intercept alone needs a separate shadow
precision hypothesis.

Write $p=C2^h3^j$ and let the source segment between the chosen cuts be

$$
2^A w'=3^Lw+D.
$$

Direct substitution gives

$$
j'=j+\ell-L,\qquad h'=h+A-a,\qquad
p'=p3^{\ell-L}2^{A-a},
$$

$$
b'=\frac{3^\ell(b+1)-2^\ell-p3^{\ell-L}D}{2^a}.
$$

One may choose $L=\ell$ and advance through the source's individual
exponents. The endpoint can be internal to a block. For
$w=(x-1)/18$, an individual source exponent $\alpha$ obeys

$$
2^\alpha w_{\rm next}=3w+(4-2^\alpha)/18.
$$

Thus a source one contributes $1/9$ and a source two contributes zero.
At full paired boundaries the maps are
$2^{s+4}w'=3^{s+2}w+d_s$, with $d=(0,1,5)$.
The source position, both phases and the intercept all remain in the state.
Choosing a new independent residue at an event would change the source.

## Shadow exhaustion is not phase contraction

If $m=v_2(Y-N)>0$ and $e_N=v_2(3N+1)$, the actual exponent equals
$e_N$ when $e_N<m$, equals $m$ when $e_N>m$, and is greater than
$m$ when $e_N=m$. The last case is cancellation of two odd units.
After a preceding target division sum $a_t$, the exact equation is

$$
3Y_t+1=(3N_t+1)+\frac{3^{t+1}p_0w_0}{2^{a_t}}.
$$

For slope class fourteen, $v_2(p_0)=h_0+1$. At exhaustion let
$\mathrm{rem}=h_0+1+v_2(w_0)-a_t$. With odd-position alignment,

$$
h'=A_{t+1}-1-v_2(w_0)-(e_Y-\mathrm{rem}).
$$

Cancellation of $h_0$ in this expression does not imply contraction:
the source division sum $A_{t+1}$ grows during the shadow epoch.

The explicit first-test family from
[[theory/g0_cycles/L2935_unbounded_ordinary_carry/_index|the unbounded ordinary-prefix construction]]
is

$$
2^{6r+10}\,0\,P\,0^{2r}2^{r+1},\qquad P=022102.
$$

After its last source-two block, whose target is 1113, the actual chart is

$$
p=14\,2^{3+6r},\qquad
b=-\frac{1+7D_{r+1}}4,\qquad
D_n=\frac{5(81^n-64^n)}{17}.
$$

The next complete return is exactly the event formula above on $pw+b$,
with its actual internal cut. There is no unconditional replacement of
$pw+b$ by $b$. The evidence reconstructs all 27 three-label
continuations for $1\le r\le40$, and checks the internal-cut
identity whenever the event lies within that continuation.

A sharper counterexample appends seventeen source ones at $r=12$.
Construct its single ordinary initial $w_0$ from the complete source
word by $w_0=(-D(3^K)^{-1}\bmod2^A)+2^A$. Its counts are
$(K,A)=(500,786)$. At the first shadow exhaustion after 1113,

$$
h_0=75,\quad m_0=76,\quad t=50,\quad
e_N=\mathrm{rem}=1,\quad e_Y=2,
$$

$$
A_{t+1}=85,\quad a_{t+1}=77,\quad h'=83.
$$

Every nonempty individual source prefix has homogeneous multiplier at
least $81/64$, so positive forcing makes the initial source value a
strict minimum. This is an ordinary open-prefix counterexample to
contraction, not to the closed-source selector. A completed
positive-intercept reset can also expand the phase, as
[[theory/g0_cycles/L8613_noncontracting_minimum_reset/_index|the guarded reset from phase nine to nineteen]]
shows.

## The unbounded source-centered W family

Set $U=(1,0,3)$ in slope class seventeen. Through $0^c2$, $c\ge1$,
the target words

$$
1\mid6111\quad(c=1),\qquad
1\mid42\mid(22)^{c-2}\mid4111\quad(c\ge2)
$$

reach $W_0=(1,-1,7/3)$. Every additional source two emits 1111 and
reaches

$$
W_t:\quad p_t=\frac{34}{3}4^t,\quad
b_t=\frac{10}{3}4^t-1,\quad(h_t,j_t)=(1+2t,-1),
$$

$$
Y+1=\frac23\,4^t(17w+5).
$$

The exact reason is $17w'+5=(81/64)(17w+5)$ on source two.
The actual integer source at the end has $w\equiv2\pmod3$, so
it pays the denominator three. This is inherited from the same source,
not chosen separately.

At the end of $0^c2^r$, $t=r-1$. If the next label is one then
$w\equiv13\pmod {32}$, and the next complete chunk is
$1^{2r-1},2$. If the next label is zero then $w\equiv0\pmod {16}$,
and the next chunk is $1^{2r-2},3$. To check the latter valuations,
the respective odd terms after removing $v_2(Y+1)$ are
$3^{2r-1}(17w+5)/2$ and $3^{2r-2}(17w+5)$; subtracting one has
valuation one and two respectively.

Advance $\ell=2r$ or $2r-1$ individual source steps. With their
division sum $A$ and internal offset $D$, both cases give

$$
h'=A-2,\quad j'=-1,\quad p'=17\,2^{A-2}/3,
$$

$$
b'=\frac{3^\ell(b_{r-1}+1)-2^\ell-p_{r-1}D}{2^{2r+1}}.
$$

This is a complete source-conditioned event. It does not repay the
ternary debt. The
[[theory/g0_cycles/L8612_seventeen_mixed_closed_returns/_index|explicit mixed closed returns]]
repay it on stated languages; the
[[theory/g0_cycles/L8611_dual_zero_run_return/_index|dual zero-run family]]
instead transfers the local integrality into the source divisor $9^c$.
Coupling these variable families around an arbitrary ordinary source
remains open.

## Controls and evidence

The general event equation follows the actual $3x+1$ map and is not
a cycle-exclusion argument. Its sign and forcing constants must be
changed for another map. Strict positive-cycle conclusions use
positive unit forcing and a positive full conductor separately.

The local research evidence retains the exact event sample, ordinary
first-test cylinders, the guarded exhaustion counterexample, W-family
next events, S2/V7 calibration, and the failed repairs described in
[[research/g0_cycles/nonone_returns/repayment_limits|the repayment limits]].
Finite checks are stated as finite; they do not select a cyclic target.
