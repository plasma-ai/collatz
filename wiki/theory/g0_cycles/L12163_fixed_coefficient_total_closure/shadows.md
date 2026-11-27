---
name: theory/g0_cycles/L12163_fixed_coefficient_total_closure/shadows
desc: "Correct valuation range, eventual suffix identity and the overflow case, with exact local counterexamples to stronger shadow assertions."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:05:00Z
---

# theory/g0_cycles/L12163_fixed_coefficient_total_closure/shadows

***

Put $g=1004872583$ and $M_0=3^{21}$. The ordinary boundary relation is

$$
2^{36+l}N'=3^{21+l}N+2^lg,\qquad
v_2(N)=l,\qquad251N\equiv16\pmod {M_0}.                 \tag{1}
$$

An affine target $z=\gamma N+\delta$, $z'=\gamma N'+\delta'$
with positive exponent word w obeys

$$
\rho(w)=\gamma2^lg+2^{36+l}\delta'-3^{21+l}\delta.       \tag{2}
$$

For an abstract identity (2), a local ordinary pair in (1) can always
be chosen by CRT from the forward dyadic congruence and the inverse
power-three residue. When $v_2(\gamma)\ge1$ and both corrections are
odd, both affine endpoints are odd 2-adic numbers. The legality argument
below therefore applies without assuming a closed ordinary source.

Here a positive word means all its exponents are positive. Positivity
of an actual closed target follows separately from its positive numerator
and positive conductor.

## Local legality and determination

A positive word taking an odd 2-adic start to an odd 2-adic endpoint
must be the actual exponent word. At the first mismatch, too many
divisions give negative valuation, which subsequent positive divisions
cannot repair. Too few give an even value; the next positive division
then gives negative valuation, or the final endpoint is even.

For $v=v_2(\gamma)\ge0$, the source congruence in (1) supplies enough
bits of the target start to determine the exponents except the last;
the total clock determines the last. For $v\ge1$, successor parity is
the parity of $\delta'$. At $v=0$ it can also depend on whether the
next source boundary is odd. A partial transition must retain that datum.

For $v<0$ even this local determination can fail. Take
$\gamma=1/16$, $\delta=12594002227$, $l=5$, and
$p=(14,1^{23})$. The words $p\mathbin{.}(1,3)$ and
$p\mathbin{.}(2,2)$ both have length 26 and clock 41. Exact local data are

| Word ending | N | N' | Target start | Next correction |
| --- | ---: | ---: | ---: | ---: |
| (1,3) | 566220133520971299930656 | 654497675308830681656615 | 35388758345073300247893 | 232919976297/16 |
| (2,2) | 428204773792862195532320 | 494964789155085661929893 | 26762798362066481222997 | 232919976299/16 |

Both source endpoints are ordinary and satisfy the inverse residue in
(1); both target windows have positive odd phases and exact valuations.
Thus the same correction and label can have distinct images when the
omitted source bits matter. These are local windows, not closed cycles.

## Large labels

Suppose $v\ge1$ and an odd rational correction $\delta$ admits
arbitrarily large labels with odd successor corrections. The actual
odd orbit of $\delta$ must reach -1. Indeed, large labels shadow each
fixed finite prefix. A prefix exceeding the block's excess budget 15
cannot occur; a hit on zero would require arbitrarily many divisions.
If the orbit continued with bounded excess, it would eventually use
only exponent one. The identity $x+1\mapsto3(x+1)/2$ would then force
$x=-1$ by 2-adic valuation. Hence the first hit is finite.

Let p be its first-hit prefix, with length o, clock c and excess $e=c-o$.
Choose l large enough that $l\ge o-21$ and $l+v-c-1\ge0$, and that
the finite prefix is forced. After p the target is a perturbation of -1
of valuation $l+v-c$. It follows p by $l+v-c-1$ ones before an exponent
at least two. If a nonempty suffix u remains, its totals and identity are

$$
n_u=22+e-v,\qquad b_u=37-v,\qquad
\rho(u)=3^{n_u}+2(\gamma/2^v)g+2^{b_u}\delta'.          \tag{3}
$$

To verify (3), use $\rho(p)+2^c=-3^o\delta$ in the concatenation
formula for $p\mathbin{.}1^{l+v-c-1}\mathbin{.}u$ and cancel
the term $-3^{21+l}\delta$ in (2). The first suffix exponent is
at least two. Thus for $1\le v\le36$ one needs $n_u\ge1$ and
$b_u\ge n_u+1$, giving $e\le14$.

There is also a case with no suffix: the block can end inside the ones.
Its clock is then $21+l+e$, so this happens only when $e=15$.
The length fits before the next exponent at least two precisely when
$v\ge37$. The eventual word and correction are

$$
w=p\mathbin{.}1^{21+l-o},\qquad
\delta'=-1-\gamma g/2^{36}.                             \tag{4}
$$

For $v\ge37$ every other excess fails at sufficiently large l.
For $v\le36$ the excess-15 case fails because the required suffix
clock would equal its length while its first exponent is at least two.

For an exact overflow example take $\gamma=2^{40}/3$,
$\delta=-65537/3$ and $p=(16)$. For every $l\ge0$,
$w=(16,1^{20+l})$ satisfies (2) with
$\delta'=-16077961331/3$. Applying a nonempty-suffix formula here
would give length and clock -3. In the signed inverse coordinate this is
$H=3833759992447475122176$, $Y=5864056531543$,
$Y'=4518872583445$. The example asserts local transport, not source closure.

For a finite state set an eventual threshold must include both the
stabilization thresholds of minus-one states and the death thresholds
of all other states. Reduced denominator depth matters: a correction of
exact denominator $3^s$ needs at least s odd steps before it becomes
integral. A displayed denominator need not be reduced.

## Scope and controls

The exponent-one fixed point for $3x+f$ is $-f$; for $5x+1$ it is
$-1/3$. Shadowing alone gives no sign or multiplier separation. Ordinary
integrality enters the construction through the same source boundaries
and, for a periodic positive word, through the conductor prime to three.
The counterexamples above refute local assertions with missing bits or a
missing overflow case; neither refutes ordinary cyclic target supply.
