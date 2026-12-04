---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/limits
title: "Finite carry limits and arithmetic scope"
desc: "Exact cycle potentials, greatest-cut height failures and arithmetic counterexamples delimit the tested repairs without excluding source-dependent continuations."
tags: []
sources: []
created: 2026-10-29T10:39:07Z
updated: 2026-10-29T10:39:07Z
---

# Finite carry limits and arithmetic scope

***

These are limitations of specified constructions. The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/_index|source-conditioned sketch]]
keeps ordinary coverage and nonterminal count restoration open.

## Why the finite recurring components do not cover an ordinary source

Every ordinary P/Q cut has integral $z\equiv10\pmod{13}$, hence
$x\geq71803$. Every proper prefix of P or Q has slope at least one
and positive offset; their endpoints are again macro cuts. Thus every
odd source label has the same lower bound. Exact arithmetic gives

$$
(3\cdot71803+1)^{41}<2^{65}71803^{41}.
$$

For a closed ordinary source,
$2^E=\prod_i(3+1/x_i)\leq(3+1/71803)^n$, so $E/n<65/41$.
In contrast the following literal finite graphs admit integer potentials
p satisfying $p(v)-p(u)\leq2$ on A rows and at most -1 on B rows.
Since A has type (17,27) and B type (12,19), every closed walk has
$0\leq2\#A-\#B=41E-65n$. It cannot be an ordinary source.

| Construction | States | Certified rows | Unresolved quotient branches | Least scale |
|---|---|---|---|---|
| Two actual returns, then P | 111 | 207 | 15 | -31 |
| Three actual returns, then P | 291 | 551 | 31 | -60 |
| Four actual returns, then P | 736 | 1413 | 59 | -84 |
| Ordinary neighbor entries | 154 | 204 | 28 | not used |
| Entry (x+9)/4 | 84 | 140 | 28 | -61 |
| Five-residue entries | 584 | 1034 | 134 | -61 |

The first three use $H=2^s z+b$ and the seven initial pairs
$(s,b)=(4,27),(7,223),(8,447),(9,849),(10,1731),(10,1761),(11,3643)$.
The neighbor entries are $x-2h$ for $1\leq h\leq16$ and
$(x-1)/2$. The last two entry families are as displayed. All windows
retain their overlaps: a row consumes the first source letter and
carries the rest into its destination, appending the actual next letter.
They do not choose successive source guards independently.

The evidence retains every reachable branch for these seeds and finite
windows and checks every row, positivity test and complete-height
envelope. It also checks reachability and all potential inequalities.
All unresolved roots have finite A/B escapes. For the first three graphs
their escape steps are respectively 34--45, 46--63 and 58--80; for the
five-residue graph they are 42--58. This is a finite certificate, not an
all-depth theorem. No ordinary-source coverage follows from the growing
number of states or from rational closed walks.

## A global height buffer does not rescue the retained neighbor components

At a greatest A input X, two proposed entries have unavoidable productions

$$
x-2:\quad\frac{729X-67}{128},\qquad
\frac{x+3}{2}:\quad\frac{243X+1151}{32}.
$$

Their differences from $M=(16X-4)/3$ are
$(139X+311)/384$ and $(217X+3581)/96$, respectively, both positive.
Removing the local height filter gives a literal 198-state graph with
368 rows and 28 unresolved quotient branches. Its four recurring
components have sizes 8,1,4,1. Every state in them is $2^s x+b$ with
$s\geq1$ and $b\geq-61$. At the actual greatest source cut any such
state has first production at least $6X-182>M$ for $X>271$.
The ordinary source floor is much larger. Thus these complete recurring
components fail even with the actual global height profile. Unresolved
quotient branches are outside this conclusion.

## An incomplete anchor pass can match counts and still raise height

For the same A/B alphabet the candidate

$$
H(x)=\frac{1184947x-9017089}{1990656},\qquad
B\longmapsto121112122123,\quad
A\longmapsto11131113112122123
$$

has both exact row identities and both counts. A greatest cut follows
B and precedes A. Among these two adjacent target rows it necessarily
charges

$$
\frac{31993569X-166251803}{4194304}.
$$

This exceeds $M=(16X-4)/3$ for
$X>481978193/28871843$, below the positive mixed-source lower bound
$595002959/5077565$. Thus this particular reset fails throughout that
mixed domain. The rational source AAB of type (46,73) has complete
source and target maxima

$$
\frac{603043725270668193546044}{581794846086789331463},\qquad
\frac{840536159327513103834248}{581794846086789331463}.
$$

It is a positive native rational height-increase witness, not an ordinary
countercycle. The failure does not extend to every incomplete anchor
pass, every phase-dependent state or every ordinary-only selector.

## Necessary orders do not characterize the actual grouped quotient

With p P-letters and q Q-letters,
$n=5p+7q$, $E=8p+11q$ and $11n-7E=-p$. If a prime ell divides
both $D=2^E-3^n$ and $3^{7h}-2^{11h}$, the determinant identity
gives $\operatorname{ord}_{\ell}(2)\mid hp$ and
$\operatorname{ord}_{\ell}(3)\mid hp$. It has no converse here.
For p=8,q=6,h=3,ell=5, the type is (82,130), five divides D,
and both orders are four, dividing 24. Nevertheless
$K_3=(3^{21}-2^{33})/139\equiv4\pmod5$ and $\gcd(D,K_3)=1$.
Resonance itself also does not imply failure of the actual grouped
divisibility selector.

If $z=S/D$ and $v_\ell(D)=e$ with $\ell^e\mid S$, the next
precision layer gives

$$
z\equiv(S/\ell^e)(D/\ell^e)^{-1}\pmod{\ell^k}.
$$

For $P^4Q^2$, $S=4235\cdot2^{32}$ and $D=2^{54}-3^{34}$.
Their residues modulo 25 are 10 and 15; both valuations are one,
and the actual rational quotient is 4 modulo five. Reducing the cycle
equation only modulo five discards this available information. It does
not prove that no local calculation can determine the quotient.

Ordinary membership can also be encoded using a modulus coprime to D
when coupled to a source-dependent real bound. If S,D are positive,
D odd, $S/D\leq B$ for an integer B, choose $2^k>DB$ and let r
be the least residue $SD^{-1}$ modulo $2^k$. Then

$$
S/D\in\mathbb Z\quad\Longleftrightarrow\quad r\leq B.
$$

The forward implication gives r=S/D. Conversely $r\leq B$ gives
$|Dr-S|\leq DB<2^k$, while $2^k\mid Dr-S$, hence Dr=S.
This detects integrality; it is not a descent construction.

A fixed-type minimum among positive rational words integral at selected
primes cannot map strictly downward inside that same domain through
edges whose coefficients preserve those prime integrality conditions.
Applying this observation requires that the proposed edge domain
include the minimum. An ordinary-only guard need not do so. Nor is
a minimum at one type automatically a minimum at a repeated type.
These domain qualifications prevent a rational-minimum obstruction from
being used as an ordinary-integer exclusion.

The finite graph inputs, exact arithmetic witnesses and all charged
productions are replayed by the linked evidence. These limitations
motivate whole-source count-debt control and faithful terminal recovery;
they do not establish that either continuation is impossible.
