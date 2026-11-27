---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge
desc: "Boundedness implies two published generalized Z-number nonexistence instances; their weighted native subproblems retain an unpaid original-integer restriction."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge

***

The [[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|published source]]
is A. Dubickas and M. J. Mossinghoff, *Lower bounds for Z-numbers*,
Math. Comp. 78 (2009), 1837–1851,
[DOI 10.1090/S0025-5718-09-02211-X](https://doi.org/10.1090/S0025-5718-09-02211-X).
Sections 1–3 state the generalized proper-residue stopping problem and
define a Z$_{p/q}$-number by $\lambda>0$ and
$\{\lambda(p/q)^n\}<1/q$ for all $n\ge0$. The definition is on
printed page 1839. The original Mahler instance is $3/2$.

[[theory/models_computation/L9570_negative_cycle_z_transfer/_index|The native negative-cycle reduction]]
proves, at author standing,

$$\text{positive shortcut boundedness}
\Longrightarrow \text{stopping at }(9,8,\{0,7\})
\Longrightarrow \text{no Z}_{9/8},$$

$$\text{positive shortcut boundedness}
\Longrightarrow \text{stopping at }(2187,2048,\{0,221\})
\Longrightarrow \text{no Z}_{2187/2048}.$$

The native encodings are $x=2g-5$ for $\{110,101\}$ and
$x=128g-17$ for $\{11110111000,11110110100\}$. The theorem also
equates existence of a Z-number at each base with existence of one ordinary
integer chain $qg'=pg+\epsilon$ whose every future weighted digit sum
is below $p/q$. This is an exact native subproblem, not a similarity claim.
No converse to boundedness, implication to the $3/2$ or $4/3$ problem,
or identification with the original seven-step binary exclusion is proved.

For the original binary macro, the general published stopping assertion
would imply its exclusion by specializing to $p=243,q=128,S=\{0,127\}$
and initial coset $106\pmod{115}$; [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/native_arithmetic|the entry dictionary]]
proves that conditional direction. It does not show the converse to the
general assertion. No general stopping theorem is assumed.

Each new grammar has exact rate $\log_2(p/q)/b$. Therefore the complete
SLOW$_C$/FAST$_{C'}$ consumer, $C<C'$, covers it: FAST must exclude it
when $C'\ge b/\log_2(p/q)$, and SLOW excludes it when
$C<b/\log_2(p/q)$. These inequalities cover every possible location of
the threshold. Both uniform suppliers remain open.

## The whole language does not satisfy the real band

The actual positive source $x=121$ follows $101,101$ to $155$.
Its normalized source is $g=63$ and its digits are $11$. But
$1+8/9>9/8$, so no continuation of this prefix satisfies the Z-tail
bound. This refutes identification of the whole formal native grammar
with the weighted sublanguage; it does not refute an unproved logical
converse between their nonexistence statements.

## Grouping does not transfer the zero/one construction to GE_bin

An affine embedding $x=Au+B$ of $qu'=pu+\epsilon$ into two native
same-profile words with offsets $c_0,c_1$ necessarily has

$$A=c_1-c_0,\qquad B=-c_0/(p-q). \tag{1}$$

For the original pair, $B=-251/115$ or $-287/115$ is nonintegral,
while $A$ is an integer. Thus even a restriction on the integer $u$
cannot give integer $x$. Multiplying the whole state by $115$ changes
the native odd offset; it does not repair the ordinary $3x+1$ identity.

For every nonempty $k$-block word of that pair with offset $B_w$,

$$\frac{251}{115}\le
\frac{B_w}{243^k-128^k}\le\frac{287}{115}. \tag{2}$$

Indeed the ratio is a weighted average of the single-block ratios, with
positive weights proportional to $243^{k-1-j}128^j$ and total
$(243^k-128^k)/115$. Both endpoints in (2) lie strictly between two
and three. Thus every grouped affine attempt (1) retains its nonintegral
constant. The proof is uniform in $k$; the evidence separately checks
all $510$ grouped words through $k=8$. Nonlinear or changing-profile
embeddings are not excluded by this argument.

For base $(3/2)^k$, a native word of that profile has exactly $k$ odd
inputs in $k$ steps and is uniquely $1^k$. There is no second word to
encode another correction. This explains the failure of the analogous
same-profile transfer for the original Mahler instance, without claiming
that every possible connection is impossible.

## A genuine zero-run source bill, with its missing recurrence

If an actual positive stopped chain has $L$ consecutive zero digits at
time $n$, integrality gives $q^L\mid g_n$. Since
$g_n\le r^n(g_0+1/(p-q))$, this pays the original source:

$$q^L\le r^n\bigl(g_0+1/(p-q)\bigr). \tag{3}$$

A theorem forcing $L/n$ above $\log r/\log q$ along unbounded times
would contradict (3). The real Z-band alone does not force it. Write
$\beta=q/p$. If successive ones are at least $L$ positions apart, all
future fractional tails are bounded by

$$\frac1{p(1-\beta^L)}<\frac1q
\quad\text{when}\quad\beta^L<(p-q)/p.$$

Exact choices are $L=19$ at $9/8$ and $L=42$ at $2187/2048$.
Arbitrary concatenations of $10^{L-1}$ and $10^L$ consequently meet
every real-tail bound, have positive entropy, and include nonperiodic codes
with bounded zero runs. Each finite prefix has a positive native realizer
in its exact $q$-power source cylinder; the evidence checks all $64$
fixtures from five independent gap choices, up to $101$ and $216$ blocks.
Their original integers vary with the prefix. They give no infinite
integer counterexample and no compactness argument in the positive integers.

Thus the zero factor has a paid exponential floor but the required actual
recurrence is unpaid. A mechanical rotation theorem does not apply to an
arbitrary selector of these two gaps. The missing input is an arithmetic
restriction on that selector for one fixed integer, beyond the real band.

## Source standing

The elementary digit and native arguments are proved here. The source's
general Proposition 3.1 is not consumed, nor is any rational-base normality
conjecture. The source card records the limited reading scope. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/evidence/_index|exact checks]] establish finite dictionaries and witnesses;
they do not prove stopping or either Z-number nonexistence assertion.
