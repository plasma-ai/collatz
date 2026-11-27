---
name: research/g0_cycles/nonone_returns/seeded_resets/shadow_limits
desc: "Exact shadow isometry, safe ordinary neutral tails and a qualified periodic budget delimit the live adaptive-continuation approach."
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# research/g0_cycles/nonone_returns/seeded_resets/shadow_limits

***

## A uniform left-shadow depth is false

For the initial $C=2$, right-$T$ family put $G=3^{16m}$ and
$X_*=(2G+15)/(17G)$. Its right critical input satisfies

$$Y_{\rm crit}-1=2\,3G(X-X_*),\qquad
X_*-1=-\frac{15(G-1)}{17G}.$$

Fix an odd $t\ge1$, write $m=2^t n$ with odd positive $n$, and define
$V_t(n)=(X_*-1)/2^{t+6}$. For distinct positive odd $n,n'$,

$$v_2(V_t(n)-V_t(n'))=v_2(n-n').$$

Indeed, the difference is a unit times
$(3^{-16\cdot2^t n}-3^{-16\cdot2^t n'})/2^{t+6}$. Elementary lifting
of the exponent gives numerator valuation $t+6+v_2(n-n')$.
Also $V_t(n)$ is odd. It therefore permutes the odd residues modulo
every $2^b$, and so does $2+3^{(t+7)/2}V_t(n)$.

Every finite admissible left word at the first-one cut has an odd
native cylinder and is realized by one of these shadow residues for
some positive ordinary parameter $m$. Hence no uniform finite bound
on this rational left shadow's grammar-exit depth exists. This does
not assert positive ordinary shadow values, survival through the much
longer right cut, or a closed source. In particular it does not refute
an adaptive ordinary-residual cover with a height-dependent price.
The evidence checks 55 complete residue domains and their one-bit
lifts; the identity proves the all-depth conclusion.

## Arbitrarily long ordinary seeded tails can be safe

Let $d\equiv3\pmod6$, $d\ge3$, and
$L=(2^d+1)/9$ at seed phases $(B,T)$. This is a positive odd integer
with $3L+1<2^d$. The first two paired rows $1/2$, $1/1$ give

$$\left(d-1,\frac{2-2^d}{6},O_1,B\right),\qquad
\left(d-1,1-2^{d-1},O_2,O_1\right).$$

The first displayed carry is the carry after the first row; it is
negative. Common 22 reaches phases $(B,B)$ without changing the
carry $1-2^{d-1}$, and common 22 can repeat. Thus for every finite
$N$ the words $11(22)^N$, $21(22)^N$ give a native seed path entirely
inside $M<2^d$.

Choose the exact odd left cylinder for the first word and add a large
positive multiple of its modulus. Then $X>0$ and $Y=2^dX+L>0$ are
ordinary integers, and the carry congruences force the right word.
This gives actual finite ordinary lifts, not a substitution of the
rational center $(-1/9,1/9)$. The evidence explicitly expands twenty
such lifts at five debts and four tail lengths.

An unqualified finite lifetime bound for all seeded paths is false.
This family does not refute a bound specific to the C=2 family or one
that first removes safe loops. Confinement can hold without termination.

## A qualified period-length budget

The frozen ordinary right input is $Y_0=(90\,3^{16m}-73)/17$. For
the fixed shadow $2222(122)^N$ of
[[theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows/_index|L8628]],

$$2^{8+5N}\mid2025\,3^{16m}-6377\ne0.$$

The positive integer on the right is less than $2^{26m+11}$, so
$5N\le26m+2$. This elementary bound suffices for that frozen interval;
no p-adic logarithm estimate is needed by the paid-cover route.

A more general qualified argument allows an arbitrary closed paired
block word $p$ of length $k$ and division sum $a$ repeated $N\ge2$
times in the ordinary shadow. Put

$$D=(2^a-3^k)Y_0-\rho(p),\qquad Q_0=26m+2.$$

If $D\ne0$, the exact repeated cylinder gives $2^{Na+1}\mid D$.
Since $3k/2\le a\le2k$, $0<\rho(p)\le4^k-3^k$, and
$Y_0+1<2^{26m+3}$,

$$|D|<4^k(Y_0+1)<2^{2k+26m+3},\qquad Na<2k+Q_0.$$

Consequently $Nk<2Q_0$ and
$N(a-3k/2)\le Q_0/2$. Every prefix of a word made of complete
$R_s$ blocks has division excess above $3/2$ no larger than the
whole word's excess. For a cut inside a block this follows because
the block begins with its ones and ends with its two twos; every
complete block has nonnegative excess.

If the actual right word agrees with this shadow throughout those
repetitions, the paired left count bound costs at most one additional
division from its internal phase. The pure seam has debt at least
$e-2$. Thus debt remains at least $11m-1$ through the repeated tail,
and its total rows from the positive seed are less than $68m+6$.
The suffix bound $G(T)<2^{T/8+9/2}$ confines the path for $m\ge3$,
since $8(11m-1)>68m+42$.

If $D=0$, $Y_0>1$ itself is an ordinary nontrivial cycle following $p$.
Only when these repetitions lie inside one original source turn may
least original rank be used: that source has $A-K\ge N(a-k)$,
whereas the primitive shadow cycle has rank at most $a-k$. This
qualified contradiction retains primitive reduction and ordinary
integrality. Without that actual-source embedding, no rank contradiction
is asserted.

The exact checks retain 324 modular periodic constructions and 324
direct integer cases. No theorem states that all long continuations
contain a repeated block, and no claim about an aperiodic tail follows.
The [[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|division-window theorem]]
already handles the frozen interval without repetition.

## Remaining logarithmic and pure-left proposals

The proposed floor $d_t\ge3d_0/4-\log_2 d_0-2$ is open. Under pure
left $R_2$, the exact coordinate $Z=17M+h_p2^d$ follows native
$3Z-17$ dynamics, with $h=(73,101,143,103)$. Positivity of $Z$ alone
supplies no uniform seed-conditioned bound, and mixed left defects
remain to be handled afterwards.

The retained structured first test uses $L=1$ and admissible
$L=1+2^r c$ with odd $c<20$, all phase pairs, and debts through 24.
Its 26464 nonempty paths have maximum length nineteen and no zero-debt
return. This is a finite first test of that repair, not a uniform
escape result. The actual source history and cumulative mixed reset
price are the missing inputs.
