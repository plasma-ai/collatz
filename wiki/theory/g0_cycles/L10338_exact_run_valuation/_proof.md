---
name: theory/g0_cycles/L10338_exact_run_valuation/_proof
desc: "The shared odd cofactor gives an exact 2-adic run law, but every finite local run type still occurs at ordinary positive sources."
tags: []
sources: []
created: 2026-10-29T20:32:00Z
updated: 2026-11-25T08:44:18Z
---

# theory/g0_cycles/L10338_exact_run_valuation/_proof

***

## Shared-coordinate derivation

Use the integral shifted coordinate $s=(m-2)n+c$.
An exponent-one step sends $s$ to $ms/2$. If its maximal finite
run has length $a$, then $s=2^{a+1}v$ with $v$ odd. At the
following descent of exponent $e$, the next shifted coordinate is
$[ms+c(2^e-2)]/2^e$. Substitution at both ends gives

$$
m^{a+1}v+c(2^{e-1}-1)=2^{b+e}v'.                       \tag{1}
$$

The same positive odd $v'$ occurs at the next run's source. For
$m=5$ one must use $3n+c$, with the requirement that the reconstructed
$n$ is an integer; $n+c$ is not the correct coordinate.

Put $X=m^{a+1}v$ and $Y=c(1-2^{e-1})$. Both are odd and
$X\equiv Y\pmod4$, because $b+e\ge2$. The 2-adic logarithm,
extended to odd units by $\log(-1)=0$, is an isometry on $1+4\mathbb Z_2$:
$\nu_2(\log(1+z))=\nu_2(z)$ for $\nu_2(z)\ge2$.
This follows directly from the series, whose later terms have strictly
higher valuation than $z$. Apply it to $X/Y$. Also
$\nu_2(\log3)=\nu_2(\log5)=2$, using $-3$ for 3's sign class.
Thus

$$
b+e=\nu_2(X-Y)=2+\nu_2(a+1-\alpha_c(v,e)),\qquad
\alpha_c(v,e)=\frac{\log(c(1-2^{e-1}))-\log v}{\log m}.
$$

All odd-unit logarithms lie in $4\mathbb Z_2$, so $\alpha_c(v,e)$
is in $\mathbb Z_2$. Finite runs make the displayed valuation finite.
The identity includes zero-length runs. An infinite ascent fixed point,
such as $m=3,c=-1,n=1$, lies outside the finite hypothesis.

## Local realization and its limitation

For arbitrary $a,b\ge1$, $e\ge2$, put $A=2^{e-1}-1$,
$M=2^{b+e+1}$, and let

$$
v_0=[(2^{b+e}-A)3^{-(a+1)}]_M.
$$

This least residue is positive and odd. Each $v=v_0+kM$, $k\ge0$,
gives an odd positive integer
$v'=(3^{a+1}v+A)/2^{b+e}$ and source $n=2^{a+1}v-1$.
Its first run has exactly $a$ ascents. The identity

$$
3^{a+1}v-1=2^{e-1}(2^{b+1}v'-1)
$$

makes the next descent exactly $e$ and its following ascent run
exactly $b$. This proves ordinary positive realization, not merely a
2-adic existence statement.

The logarithm maps $1+4\mathbb Z_2$ onto $4\mathbb Z_2$; its inverse
is the convergent exponential on that set. Dividing by $\log3$ maps
onto $\mathbb Z_2$. Thus the isolated run law places no restriction
on the possible digits of $\alpha$ without an ordinary size or shared
cofactor condition. This surjectivity does not allow independently
chosen local data to close around a cycle.

## Controls and verification scope

The exact evidence checks 6589 finite states for $m=3,5$,
$c=-1,1,5,59$, $0\le a\le30$, odd $v<80$, whenever the reconstructed
ordinary source is a positive integer and the subsequent run is finite.
It includes $b=0$ and replays all eight native cycle controls. It checks
four complete 1024-residue logarithmic permutations and 216 local
types ($1\le a,b\le6$, $2\le e\le7$) at three positive lifts.
The logarithmic computation uses a power series with explicit guard
precision, and checks that every compared valuation is below the
precision ceiling. The infinite identities follow from the proof above.

For $c=-1$, $\log(-1)=0$ makes the logarithmic shift the same as
for $c=1$. The law alone therefore cannot distinguish their cycles.
Offsets five and 59 change the literal additive term and its logarithm.
The multiplier-five controls use $3n+c$ and $\log5$. The complete
ordinary shared endpoints are necessary in all cases.

## Formal counterparts

The two analytic facts this proof uses have formal counterparts
stated and proved in the
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis and the Riemann
hypothesis for Dirichlet L-functions, whose local-field library holds
them]], at the cleanup commit its card names (statements read,
proofs not read, nothing built here; they lie outside the five
theorems the card accepts, and no record cited there covers them).
They are stated there for every characteristic-zero
nonarchimedean local field with absolute ramification index $e$ and
residue characteristic $p$; at $\mathbb Q_2$, $e=1$ and $p=2$.
`GroundTheory.LocalField.logSeries_sub_self_mem` gives
$\nu(\log(1+x)-x)\ge a+1$ whenever $\nu(x)\ge a$ and $e<(p-1)a$; at
$\mathbb Q_2$ this is the isometry above for $\nu_2(z)\ge2$.
`GroundTheory.LocalField.logValBallEquiv` and
`GroundTheory.LocalField.expSeries_logSeries` make the logarithm an
isomorphism of topological groups from the units congruent to 1 modulo
the $n$-th power of the maximal ideal onto the elements of valuation at
least $n$, with the exponential series as inverse, whenever
$e<(p-1)n$; at $\mathbb Q_2$ with $n=2$ this is the map from
$1+4\mathbb Z_2$ onto $4\mathbb Z_2$ used above.

The same development proves a discrete logarithm,
`GroundTheory.Global.Cyclotomic.padicUnitsLog` (also outside the five
accepted theorems, statement read only). At $l=2$ it is a
continuous homomorphism from $\mathbb Z_2^\times$ onto $\mathbb Z_2$
whose kernel is $\{\pm1\}$ and which sends 3 to 1. The logarithm of
this proof is $\log(-3)$ times it: both are continuous homomorphisms
that vanish on $\pm1$ and agree at $-3$, which generates
$1+4\mathbb Z_2$ topologically. Since $\nu_2(\log(-3))=2$, the run law
reads, with $\operatorname{plog}$ this discrete logarithm,

$$
b+e=\nu_2(X-Y)=2+\nu_2(\operatorname{plog}X-\operatorname{plog}Y).
$$

For $m=3$ this is the displayed law, since then
$\operatorname{plog}X-\operatorname{plog}Y=a+1-\alpha_c(v,e)$; for
$m=5$ the two differences have the same valuation, because $\log5$ and
$\log(-3)$ both have valuation 2. This renormalization is the corpus's
own remark, not a statement of the development, and has not been
independently reviewed.

Nothing is imported. Mathlib at the version this corpus's Lean project
pins has no $p$-adic logarithm or exponential (a search by name), the
development builds on a different Mathlib, and this claim has no Lean
proof. The statement and the tier are unchanged.

## Roadmap

Composing these identities around a cycle imposes the original full
affine fixed-point divisibility. A unit-specific nonvanishing theorem
is still missing. Neither the coordinate identity nor local realization
is a flat-cycle exclusion or a reverse reduction to any Diophantine
conjecture.
