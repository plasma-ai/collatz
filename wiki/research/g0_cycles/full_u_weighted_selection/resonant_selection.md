---
name: research/g0_cycles/full_u_weighted_selection/resonant_selection
desc: "Refined conductor units, rational-cycle images, scoped residue obstructions, and ordinary inverse-lattice repairs of periodic target selection."
tags: []
sources: []
created: 2026-10-29T05:25:07Z
updated: 2026-10-29T09:12:34Z
---

# research/g0_cycles/full_u_weighted_selection/resonant_selection

***

The [half-target sketch](target_admission.md) remains open outside its
proved literal languages. This account isolates the arithmetic left by
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|the twenty-one-edge conductor spectrum]],
and records the scope of the selection failures and their constructive
repairs. All arguments and computations here have author standing.
The [exact controls](evidence/resonant_controls/_index.md) retain their
inputs and check both positive and negative outcomes.

## Refined ordinary conductor

For a bare template with totals (n,b), put $c=2^b-3^n$ and
$L=Q+\sigma c$. With $X=S+\sigma$, a block with l fixed edges has

$$
2^{b+l}X'=3^{n+l}X+2^lL,
\qquad DX=LT,
\quad D=2^a-3^t.
$$

Remove all factors two and three from L to form K, and let
$g=\gcd(D,K)=\gcd(D,L)$. Ordinary closure gives the integer
$\widetilde X=gX/L$, with recurrence

$$
2^{b+l}\widetilde X'=3^{n+l}\widetilde X+2^lg.
$$

For every prime $p\mid g$, the truncated valuation
$\min(v_p(\widetilde X),v_p(g))$ is phase-invariant. Below $v_p(g)$,
the two terms on the right have different valuations; at or above it,
both remain divisible by that power. Consequently
$g'=\gcd(\widetilde X,g)$ is phase-invariant, including for prime
powers. A bare positive word w of totals (n,b) gives the affine target

$$
z=\frac{(\rho(w)+c)X}{L}-1
  =\frac{(\rho(w)+c)\widetilde X}{g}-1,
$$

whose boundary denominator is exactly

$$
d=\frac{g/g'}{\gcd(g/g',\rho(w)+c)}.                 \tag{1}
$$

The concatenated words are $(1^{l_j}w)_j$. Their closed positive-word
formula supplies positivity, odd denominator and exact valuations.
Boundary integrality, equivalently $(g/g')\mid\rho(w)+c$, then makes
the whole target ordinary by intersecting its dyadic forward
denominators with its odd closed denominator. Leastness is used only
after that admission.

For the twenty-one-edge template,

$$
(n,b)=(21,36),\quad c=58259123533,\quad
L=852131950384=848g_*,\quad
g_*=1004872583=11\cdot13\cdot191\cdot36791.
$$

Odd block count excludes 53 from D. Every proper divisor of $g_*$
has a box-free word in L11060's complete spectrum. A least-source
survivor must therefore have $g=g_*$ and $g'=1$. Since
$\widetilde X=X/848=N$, the surviving ordinary boundaries satisfy
$\gcd(N,g_*)=1$, as well as

$$
L_f-4J=1398020k,
\qquad k\ge1,\quad J\text{ odd},\quad J\ge2175321.
$$

This is a necessary stratum, not an ordinary source construction.

Let $\Phi_0=0$ and $\Phi_j=\sum_{i<j}(l_i-4)$, using indices
$i=0,\ldots,J-1$. For $p\mid g_*$ and $y=2/3\pmod p$, expansion
of the block affine constant gives

$$
T_0\equiv3^{t-21}y^4\sum_{j=1}^{J}y^{\Phi_j}\pmod p.       \tag{2}
$$

Indeed the j-th summand of T has all earlier powers of two, all
later powers of three, and its own factor $2^{l_j}$; use
$2^{40}\equiv3^{25}\pmod p$. The exact closure is
$DN=g_*T$, so a conductor-unit survivor needs
$v_p(T)=v_p(D)-1$. The phase sum is a p-unit only when $p\Vert D$.
Dropping higher prime powers would strengthen the conclusion falsely.

## Rational images and the published finiteness question

Equation (1) gives a positive odd rational unit cycle with denominator
d. Clearing that denominator gives a cycle for the shortcut map
$T_d(x)=(3x+d)/2$ on odd x and $x/2$ on even x. Every phase is
coprime to d, because its denominator is reduced and d is prime to six.
This is “primitive” in the coprimality sense used in
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's rational-cycle paper, section 3 and section 3.1]].
It does not assert that the displayed word has minimal period.

In the ordinary conductor-unit stratum, four retained bare words give
the integer images

$$
Y_{11}=9714N-11,\quad Y_{13}=16290N-13,\quad
Y_{191}=65084N-191,\quad Y_{36791}=208059662N-36791.
$$

Their exact words are in L11060's spectrum and are replayed by the
controls. The image construction on unmarked rotation classes has
finite fibers: a fixed target cycle has finitely many boundary values
z, each determines $X=(z+1)L/(\rho(w)+c)$, and at the template
boundary $(h,U)=(2,3)$ the ordinary physical phase is $x=(X-2)/2$.
One such x determines its entire ordinary orbit. General injectivity
on rotation classes is not needed or asserted.

Thus the Finite Primitive Cycles Conjecture for any one of
$d=11,13,191,36791$ implies finiteness of the primitive ordinary
template sources in this conductor-unit stratum, **without leastness**.
This is a conditional implication, not a use of the conjecture as a
theorem. It gives no emptiness conclusion and no half-target supplier.
Globally least nonfixed cycles are already finite: their least odd
period is one fixed integer, and their clock is strictly less than
twice that period, leaving finitely many positive words. Applying the
finiteness conjecture only to least sources would add nothing.

The classical Collatz conjecture implies the restricted half-target
statement by absence of its source. No converse, and no implication
between the finiteness conjecture and the actual hardest exclusion
gap, is proved here.

The four images do not provide independent conductors. Writing their
coefficients as $u_d$, they satisfy
$u_e(Y_d+d)=u_d(Y_e+e)$; eliminating them returns the original N
recurrence. Two different prime-image numerators also share the factor
$g_* /(de)>1$, so their difference cannot be the signed
$2^a3^b$ of one adjacent exponent transfer. The proposed direct
smooth transfer between those image classes is impossible.

The ordinary finite window with block counts $(4,5,4,6,4,4,5)$
simultaneously realizes both physical tracks and all four integer
images, with 358 exact physical steps and unequal endpoints. CRT
imposes the dyadic path and $N_0\equiv1\pmod{g_*}$ together.
This tests local compatibility; cyclic ordinary S is still missing.

## Limits of local residue selection

Write $A=3^{25}$, $B=2^{40}$, so $B-A=251g_*$. A four-block
acts by $N'=(AN+16g_*)/B$. On a surviving source, an affine target
$z=\gamma X+\delta-1$ with integer $\gamma X$ has, modulo $g_*$,

$$
\rho(w)\equiv A(\delta'-\delta)\pmod{g_*}.          \tag{3}
$$

L11060's complete negative search covers all positive (25,40) words,
not just words starting with four ones. It therefore forces a change
of delta modulo $g_*$ at every four-block. A rule depending only on
a fixed finite word window fails on a sufficiently long four-run
**if that run occurs in an ordinary survivor**. No such source is
exhibited. Complete-order state selection is outside this restriction.

A related finite graph gives an exact test of universal local residue
rules. The numerator extrema for positive (25,40) words are

$$
\rho_{\min}=847255055011,
\qquad \rho_{\max}=18508485020727521.
$$

The common strict contraction A/B bounds every positive cycle built
from such blocks between $\rho_{\min}/(B-A)$ and
$\rho_{\max}/(B-A)$. If its denominator divides 251, its scaled
odd boundary Y is therefore in $[844,18418738]$. Complete exact
iteration of $3Y+251$ on this interval, checked again by forty
shortcut steps at every start, gives 211207 retained edges and just
one directed cycle: $27781\leftrightarrow29287$.

For q prime to $6g_*251$, the source residue map has fixed class
$N=16/251\pmod q$. A rule $\delta=f(N\bmod q)$ valid on every
local transition has equal deltas there, contradicting (3).
For $q=251^hm$ with m prime to $6g_*251$, retain that fixed class
modulo m. Modulo $251^h$, the source affine map has an odd cycle
of length $251^h$: its slope is one modulo 251 and its translation
is a unit, and the geometric-sum valuation gives the exact return
valuation. Evaluation of the target identities at the real fixed
point $N_*=16/251$ would give a rational target of denominator
dividing 251 with an odd number of (25,40) blocks, contrary to the
complete graph.

Here the constant coefficient $\gamma848$ must have dyadic
denominator dividing 16. On an ordinary conductor-unit source
containing a four-block, this follows if $\gamma X$ is integral at
all boundaries: the odd part of the common gcd of the N values
divides $g_*$, hence is one, and $\min v_2(N)\le4$.
The obstruction concerns rules on **every local residue transition**.
It does not exclude a rule restricted by actual ordinary cyclic
admission, a modulus chosen to encode the whole source, or a periodic
state choice depending on its complete order.

## Reset repairs and their precise limits

[[theory/g0_cycles/L11062_two_state_half_targets/_index|The forward-lattice two-state construction]]
supplies every order with $l\in\{4,5,6\}$.
The nine original parameter pairs fail on $W=(4,6,6,7,5)$;
enlarging those offset graphs and allowing dyadic clock redistribution
with coefficient denominators dividing 64 and actual letter integrality
still gives no returning W path. This is a failure
of specified target systems, not of ordinary source admission.

There is a compressed rational control retaining the refined unit
residues: repeat W 349505 times and follow it by 2796042 fours.
It has $(J,t,a)=(4543567,116385215,184538720)$ and
$L_f-4J=2\cdot1398020$. Exact modular matrix powering gives

| p | D modulo p squared | T modulo p |
| --- | --- | --- |
| 11 | 77 | 2 |
| 13 | 130 | 5 |
| 191 | 19864 | 13 |
| 36791 | 1174037601 | 294 |

Nevertheless its N at the start of the W run is less than $2/9$,
so ordinary S is absent. The bound uses
$\lambda_W>1$, $\mu_W/(\lambda_W-1)<1$,
$\lambda_4^8\lambda_W=3^{333}/2^{528}<9/10$, and
$N_*=16/251<1/10$ in the exact cyclic affine formula. The control
does not reach the large-minimum regime.

[[theory/g0_cycles/L11063_inverse_lattice_resets/_index|The simultaneous inverse ordinary lattice repairs W and every order over {4,5,6,7}]].
When all l are at least four,

$$
V=(251N-16)/(16\cdot3^{25})\in\mathbb Z_{>0},\quad
V\equiv231\pmod{251},\quad
2^{40+r}V'=3^{25+r}V+3^r-2^r,
\quad r=l-4.
$$

One coefficient $K=33143374183477518$ admits targets
$(KV+Y)/251$ with anchors $Y=27781,29287$. Four swaps the anchors;
five, six and seven each reset both to 27781. The periodic state
seam closes before ordinary admission and leastness are consumed.

That particular coefficient and those anchors have no fixed-block-clock
transition for any $l\ge8$, on the same inverse lattice. To see the
infinite tail, write

$$
z=\frac{K}{16A}N+q_Y,
\qquad q_Y=\frac{AY-K}{251A}.
$$

Its difference from $q_Y$ has two-valuation $l-3$. From the lower
anchor, the first 22 signed odd steps of $q_Y$ have clock 38 and
end at 7. Their excess 16 exceeds the block's available excess 15;
they are forced for $l\ge42$. Exact decoding excludes $8\le l\le41$.
From the upper anchor, the first 21 steps have clock 34 and end
at -1. For $l\ge38$ append $l-38$ one-steps. The remaining
38 odd steps must have clock 40 and begin in the l-independent class

$$
-Kg_*3^{-63}-1\equiv1187500766425\pmod{2^{41}}.
$$

This uses $16\mid N'$ at the next boundary. The forced suffix
already consumes 44 divisions after 22 odd steps. Exact decoding
excludes $8\le l\le37$. Other coefficients, states and cut
locations are not excluded.

Clock borrowing has a separate limitation. A four-block forces
$2^{40}\mid V$, which can pay a temporarily dyadic target coefficient.
After an eight-block, the two virtual paths begin respectively at
$(K/2^{16},47)$ and $(K/2^3,15301)$. At V=0 the following fours
act by 25 accelerated forcing-251 steps. Each virtual path reaches
an eight-block cycle that decreases the coefficient's two-exponent
by 50. It never restores an even integral coefficient for a non-four
boundary, where V is odd. This is not an obstruction to an actual
finite four-run: its ordinary odd endpoint eventually changes the
virtual path.

Retaining that endpoint gives the whole macro $8,4^k$:

$$
2^{44+40k}V'=3^{29+25k}V+65\cdot3^{25k},\qquad
V'\text{ odd},\quad V\equiv231\pmod{251}.
$$

Both anchors fail the exact clock for every $0\le k\le40$.
The stated failure is fixed by the forced low bits; the sampled
excesses beyond the required clock depend on the CRT representative.
Arbitrary k and a different slope or cut remain open.

## Signed lattice continuation

[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|A signed inverse coordinate works without a minimum fixed-edge count and gives three returning target patterns]].
For every l at least zero, the same ordinary source satisfies

$$
Z=(251N-16)/3^{21}\in\mathbb Z_{>0},\quad
Z\equiv184\pmod{251},\quad
2^{36+l}Z'=3^{21+l}Z+16\cdot3^l-81\cdot2^l.
$$

For $H=200053244096182$, targets $(HZ+Y)/251$ give the returning
patterns $(5)$, $(4,5)$ and $(4,0,5,5)$, in every concatenated order.
The zero-block pattern uses the negative additive term and returns
through four states. This supplies a tested construction beyond the
minimum-four restriction. The six retained witnesses, rather than
the search for them, are the theorem's evidence.

The merger that finds them can be reconstructed from the positive
prefixes $(1,1,1,1,12,1)$ and $(4,1,6,2,1,3)$, both of length six
and clock 17, with numerator difference $6\cdot3^6$. They merge
the ordinary starts 1887 and 1893. A common twenty-word suffix of
clock 24 gives the five-block reset. This is a concrete construction
mechanism, not a classification of all possible mergers.

The [actual-order selection account](actual_order_selection.md) gives
the exact limit of total closure at a fixed coefficient, including
arbitrary power-three denominator depth and infinite correction sets.
It also excludes ordinary survivor orders with at most 64 non-four
labels and the dense family $(0,9)^h,(5)$, without bounding their length.
These results leave a periodic target for the actual arbitrary block
order open, using its paid ordinary lattice and possibly a coefficient
or target cut locations chosen from the whole order. The returning
zero-block path shows that the signed coordinate can support such
constructions; it does not prove universal acceptance. The alternative
strict mixed-cut supplier and arbitrary physical-source coverage also
remain open. Rational full U, ordinary finite windows and marginal
congruences still omit the complete ordinary cyclic S condition.
