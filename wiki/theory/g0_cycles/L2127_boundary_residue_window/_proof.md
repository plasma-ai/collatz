---
name: theory/g0_cycles/L2127_boundary_residue_window/_proof
desc: "Ordinary word cylinders, explicit size bounds, closing-defect identities and the exact nonzero-defect continuation ranks."
tags: []
sources: []
created: 2026-10-27T00:45:00Z
updated: 2026-10-27T00:45:00Z
---

# theory/g0_cycles/L2127_boundary_residue_window/_proof

***

## The ordinary window

The positive rational cycle of the concatenation ef exists because its
denominator is $P^2-p^2=DM>0$. Its values are odd 2-adic units: each
rotated numerator and its denominator are odd. Write its half starts
$x^*,y^*$. Unrolling both halves gives

$$x^*+2^hy^*=S,\qquad x^*-2^hy^*=G/M.$$

For a word of total b, its exact ordinary itinerary, including an odd
endpoint, is one residue class modulo $2^{b+1}$. Indeed its endpoint
is $(3^t x+\rho(w))/2^b$, and requiring that endpoint to be odd gives
one class modulo $2^{b+1}$ since 3 is invertible there. This condition
also gives every prescribed intermediate step: a nonintegral dyadic
denominator at an intermediate value cannot disappear under subsequent
multiplication by 3, addition of 1, and division by powers of two.
Backward substitution from an odd endpoint likewise shows each earlier
integral value is odd.

Thus the two 2-adic cylinders are

$$x=x^*+2^{a+h+1}k,\qquad
y=y^*+2^{a-h+1}\ell,\qquad k,\ell\in\mathbb Z_2.$$

An ordinary boundary pair has sum S by unrolling its sum-closure
equation. Holding this sum fixed forces $\ell=-2^hk$, and hence

$$n=x-2^hy=G/M+2^{a+h+2}k.$$

Since M is odd, this is exactly the stated congruence. Conversely,
for an ordinary integer n in that class, the expressions
$(S+n)/2$ and $(S-n)/2^{h+1}$ lie in those cylinders. They are
ordinary integers: their only possible denominators are powers of
two, and the cylinder condition removes them. The inequalities
$-S<n<S$ give positivity. Every subsequent literal value is positive.
This proves both directions, all divisions, and uniqueness.

Subtracting the two unrolled paths gives $PU_t=pn-G$.
Consequently orientation reverses exactly when n is strictly between
0 and G/p. If G=0 that interval is empty.

## Size and distance

For a positive t-letter word of total b, every prefix satisfies
$E_j\le b-t+j$. Therefore

$$\rho(w)<3^t2^{b-t}.$$

The exact maximum is

$$C(t,b)=3^{t-1}+2^{b-t}(2\cdot3^{t-1}-2^t).$$

Putting all excess mass in the first letter simultaneously maximizes
every nonempty proper prefix, proving the formula, also for t=1.
With $B=3^t2^{a-t}/D$, substitution yields

$$S<B(1+2^h),\qquad
S\le(1+2^h)C(t,a)/D.$$

In particular $x_0<B(1+2^h)$, $y_0<2B$ and $x_t<2B$.
A search truncated below these bounds is a box test, not exhaustive
coverage of its cell.

Set $\delta=y_0-x_t$ and $\eta=y_t/2^h-y_0$. Sum closure gives
$x_0=y_t-2^h\delta$, so

$$U_0=2^h(\eta-\delta),\qquad
U_t=-2^h(\eta+\delta),$$

$$U_0U_t=2^{2h}(\delta^2-\eta^2),\qquad
Mn-G=-2^{a+h+1}\delta.$$

Thus the proposed orientation inequality is exactly
$|\delta|\ge|\eta|$. A non-source reversal needs
$|\eta|>|\delta|\ge2$, because a nonzero difference of odd integers
is even. This does not exclude $\delta=0$. In that case
$x_t=y_0,y_t=x_0$: it is exactly an actual source, not a dispensable
boundary case. Conversely such a source has zero defect.

## Compatible continuation

After the seam, try to continue x with f and y with e, requiring
their actual ordinary valuations. For prefixes of length j,

$$x_{t+j}-y_j=-3^j\delta/2^{F_j},\qquad
y_{t+j}-x_j=2^h3^j\delta/2^{E_j}.$$

The reference paths on the right are odd ordinary paths. The
cylinder calculation proves that both continued paths follow their
prescribed prefixes exactly when
$F_j+1\le\nu_2(|\delta|)$ and
$E_j+1\le\nu_2(|\delta|)+h$. This statement covers $0\le j\le t$;
longer continuations use the alternating concatenations f,e and e,f.

For a shifted compatible window define normalized coordinates
$R_i=2^{\max(-h_i,0)}x_i$, $T_i=2^{\max(h_i,0)}y_i$ and
$\Delta_i=R_{i+t}-T_i$. Its identical prescribed forcing terms cancel:

$$2^{\alpha_i}\Delta_{i+1}=3\Delta_i,\qquad
\alpha_i=e_i+\min(h_{i+1},0)-\min(h_i,0)\ge1.$$

The positivity of alpha follows directly by considering the signs
of $h_i,h_{i+1}=h_i+f_i-e_i$; when a sign changes the relevant
exponent is bounded below by e_i or f_i. If the defect is nonzero,
its 2-adic valuation strictly decreases at every forward shift.
Thus only finitely many shifts are compatible.

Backward, the prescribed preceding values are

$$x_{-1}=(2^{f_{t-1}}x_0-1)/3,\qquad
y_{-1}=(2^{e_{t-1}}y_0-1)/3.$$

Compare them with the existing last values of the opposite paths.
Their numerator differences are $-2^{f_{t-1}+h}\delta$ and
$2^{e_{t-1}}\delta$, respectively. Both are integral exactly when
$3\mid\delta$. When integral they are positive odd integers and
realize the prescribed positive exponents. Normalization changes
only powers of two, so each backward shift reduces the 3-adic
valuation of the nonzero defect by exactly one. There are precisely
$\nu_3(|\delta|)$ such shifts.

At zero defect both valuations cease to be finite ranks. The same
cancellation works for other odd forcing coefficients; the
forcing-59 closed source also has zero defect. This proof therefore
does not supply the missing unit-source exclusion.

## Exact witnesses and scope

At $(t,a,h,x_0,y_0)=(17,27,2,2369,107)$ one has $\delta=-486$.
Five compatible inverse shifts reach $(h,x_0,y_0)=(4,2493,27)$,
whose defect is $-128$ and which has five compatible forward shifts.
The evidence replays the literal paths and checks both termination
points.

An overlap reduction is false even with all values above one:

$$X=(19,29,11,17,13,5),\qquad Y=(27,41,31,47,71,107).$$

Their words are e=(1,3,1,2,3), f=(1,2,1,1,1), with t=5,a=8,h=2.
They are disjoint, satisfy $S_0=S_t=127$, and have
$U_0=-89,U_t=-87$. They satisfy, rather than refute, the proposed
orientation inequality. Neither this witness nor finite residue
checks prove that inequality. All results here are author-recorded.
