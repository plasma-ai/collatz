---
name: theory/g0_cycles/L13045_two_prefix_integer_lattice/_proof
desc: "Exact odd cylinders, their difference lattice, and rational interval certificates."
tags: []
sources: []
created: 2026-10-29T23:55:00Z
updated: 2026-10-29T23:54:08Z
---

# theory/g0_cycles/L13045_two_prefix_integer_lattice/_proof

***

For a word $w$ of length $t$ and mass $b$, its affine endpoint is
$(3^t x+\rho(w))/2^b$. That endpoint is an odd integer precisely when

$$3^t x+\rho(w)\equiv2^b\pmod{2^{b+1}}.$$

Three is invertible modulo this modulus, so this gives the stated unique
residue $q_w$. It also ensures all intermediate rows are exact odd rows.
To see this without assuming the intermediate divisions, expand the
endpoint congruence after the first $j$ letters: the remaining numerator
is odd, and multiplication by the remaining power of three is odd.
Reduction modulo $2^{A(w[:j])+1}$ gives
$3^j x+\rho(w[:j])\equiv2^{A(w[:j])}$ modulo that power of two.
All intermediate affine values are positive when $x>0$. In particular
$q_w$ is odd and nonzero, and its positive lifts are exactly the positive
ordinary inputs with these exponents.

Let the two inputs be $x,y$. Equal prefix counts give
$y-x\equiv q_\beta-q_\alpha\pmod Q$. Conversely any difference in this
lattice is realized: take $x=q_\alpha+Qn$ and $y=x+L_0$, and choose $n$
large enough that both inputs are positive. Both then belong to their
respective exact cylinders. This is an assertion about two finite ordinary
paths; it does not impose a common closed source on their endpoints.

Set $d_j=A(\alpha[:j])-A(\beta[:j])$. Subtracting the two affine rows gives

$$y_j-2^{d_j}x_j
 =L_j=\frac{3^jL_0+c_j}{2^{B_j}}.$$

Consequently the three inequalities in the statement are exactly

$$L_0\ge\ell:=\frac{2^{B_j}-c_j}{3^j},\qquad
L_0<\frac{-c_{j+1}}{3^{j+1}},\qquad
L_0\le\frac{-m2^{B_{t-1}}-c_{t-1}}{3^{t-1}}.$$

The first integer in $R+Q\mathbb Z$ at or above $\ell$ is
$R+Q\lceil(\ell-R)/Q\rceil$. The interval contains a point of that lattice
if and only if this first point satisfies both upper bounds. This proves
the exact criterion, including strictness at the crossing.

For each retained pair, the evidence checks $d_{t-1}=1$ and the final
outgoing exponents $(\alpha_{t-1},\beta_{t-1})=(1,2)$. Their exact ordinary
valuations force $x_{t-1}\equiv3\pmod4$ and $y_{t-1}\equiv1\pmod8$.
Hence $M=2x_{t-1}-y_{t-1}\equiv5\pmod8$; if positive, $M\ge5$.
It is therefore legitimate to use $m=5$ for these five pairs.

The retained inputs have lengths $39,31,60,463,46$, in asset order.
`util/prefix_lattice.py` reconstructs both cylinders, checks every recorded
crossing using exact fractions, and rejects any nonempty interval. In the
first pair the lower endpoint is $129763802/14348907$, the strict upper
endpoint is $98892778954/10460353203$, and the first admitted lattice point
is $6283969546940995598$. The latter already exceeds the strict upper
endpoint. The code also checks the terminal upper bound and the other four
complete pairs; neither a numerical approximation nor an orbit cutoff
enters. The inputs are independently of the regenerable output: their
literal words, crossings, full-source block labels and starting phases are
retained in the asset named on the card.

Every completing ordinary source would have to realize these same two
ordinary prefixes, so the exclusions are uniform over the completing
tails. No conclusion is drawn for a different prefix pair. Negative and
multiplier-five cycles have different affine numerators and cylinders;
the ordinary $(1,2)$ terminal residue is not imported into those controls.
