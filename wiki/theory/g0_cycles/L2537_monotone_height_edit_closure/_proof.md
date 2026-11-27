---
name: theory/g0_cycles/L2537_monotone_height_edit_closure/_proof
desc: "Positive cyclic coefficients justify forced height edits; integer carries provide exact terminal and internal bounds."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2537_monotone_height_edit_closure/_proof

[[theory/g0_cycles/L2537_monotone_height_edit_closure/_index|Claim]]

***

Every target has the same total length K, total exponent sum A,
and positive determinant $D=2^A-3^K$ as the source. Its cyclic
phase at any unit boundary is a positive linear combination of the
unit forcing numerators. Indeed compose the affine unit maps around
that boundary and solve its return equation: every coefficient is
positive and the denominator $1-3^K/2^A$ is positive. Hence
increasing any coordinate of the choice vector increases every
boundary phase. Inside a fixed target unit, every phase is an
increasing affine function of its entering phase.

Suppose a current vector c has an excessive phase in unit i.
Any feasible vector f above c cannot retain $f_i=c_i$: its entering
phase would be at least the current one, and the same local word
would still exceed the bound. Thus every feasible f above c satisfies
$f_i>c_i$. This justifies increasing that coordinate by one. It also
justifies simultaneous increases of all violating coordinates.

Inductively, every feasible vector above the initial a stays above
the current vector. If a violating coordinate is already maximal,
there is no such feasible vector. Otherwise each round strictly
increases the sum of coordinates, which is bounded by $\sum_iL_i$.
The procedure terminates. A successful final vector is feasible and
lies below every feasible vector above a, proving the least-vector
claim. No assumption that a local peak decreases under an edit is
needed; the argument uses positivity at a fixed local choice.

For extension completeness, let c be a feasible vector below a
desired feasible vector f, with c different from f. Increase one
coordinate where $c_i<f_i$ and close again. The forcing argument
keeps the new least vector below f, and it is strictly above c.
Repeating reaches f in finitely many increases. Thus exploring
these closed extensions enumerates exactly the feasible choice
vectors. The search can be exponential; completeness is not a
uniform complexity or nonvanishing result.

Full word composition proves the literal last-to-first return. Since
all target exponents are positive, all rotated numerator phases are
odd over the common odd D, and the rotation identity gives every
exact valuation. Let $G=\gcd(D,\rho_u)$ and $q=D/G$. A target
preserves the source conductor in the sense $q_v\mid q$ exactly
when $G\mid\rho_v$. This tests all prime powers simultaneously.
At an ordinary source G=D, it makes every target phase ordinary.
If the source is primitive and the target nontrivial, the target's
primitive period is at most K, and its maximum is strictly below
M. This proves the original-rank implication.

## Concrete rotations and finite integer carries

Take source units $B_s=1^s22$ and target choices
$t_{s,c}=1^{s+1-c}3\,1^c$, $0\le c\le s+1$.
Successive choices exchange 13 for 31. The numerator increase is

$$
\rho_{s,c+1}-\rho_{s,c}=6\,2^{s-c}3^c>0,          \tag{1}
$$

so the theorem applies. Each unit still has length s+2 and sum s+4.

For the first two choices write $\epsilon_i=c_i\in\{0,1\}$ and
$w_i=2^{s_i+1+A_{<i}}3^{K_{>i}}$, $W=\sum_iw_i$.
Then $7W=\rho_u+D$ and the full conductor equation is the exact
integer equality

$$
3\sum_i\epsilon_iw_i-W=kG,\qquad
\left\lceil-\frac WG\right\rceil
\le k\le\left\lfloor\frac{2W}G\right\rfloor.    \tag{2}
$$

The quotient is not discarded: with source root x and target root
y it is $k=q(y-x)$ and is even. If $x_i,y_i$ are their unit
boundary phases, put $\eta_i=q(y_i-x_i)$. On a full-conductor
target, q times every source and target phase is an odd integer.
The exact unit carry equation is

$$
2^{s_i+4}\eta_{i+1}
=3^{s_i+2}\eta_i+q\,2^{s_i+1}(3\epsilon_i-1).     \tag{3}
$$

Positivity and the original height bound give the finite intervals
$-qx_i<\eta_i<q(M-x_i)$, together with the analogous constraints
at every internal odd phase. For an ordinary source q=1. Thus these
are bounds from one actual finite source, not unconstrained residues.
The theorem's operation enforces all internal height inequalities.

For a fixed even integer $\eta_i$, at most one binary choice gives
an even integer $\eta_{i+1}$. To see this, (3) first forces
$2^{s_i+1}\mid\eta_i$. Write $\eta_i=2^{s_i+1}t$; then

$$
3^{s_i+2}t+q(3\epsilon_i-1)=0\pmod {16}.           \tag{4}
$$

The two values differ by $3q$, an odd number, so cannot both vanish
modulo 16. This is a deterministic carry extension once a carry is
fixed, not a guarantee that any admissible terminal carry exists.

For all rotations, (3) is replaced by the equally exact equation
$2^{A_i}\eta_{i+1}=3^{K_i}\eta_i+
q(\rho_{t_{i,c_i}}-\rho_{u_i})$. Its terminal quotient lies
between the least and greatest full target numerator differences
divided by G, with ceiling and floor at the endpoints. The retained
checks verify these integer bounds and all intermediate carries.

## A complete binary failure and its enlarged repair

The retained source with G=497 has K=102, A=162 and 30 units.
Starting with all binary choices zero, the first forcing round
requires choices one at zero-based indices

    0,1,2,4,15,16,17,19,25,26,27.

The second requires indices 3,5,13,18. At this forced vector unit
one still has a phase at least M, although its choice is already
maximal. In common-D numerator coordinates its excessive peak is
390169755414688494957147932186452033486284309251531;
the source peak is
386740930859355998174853308696775112278624676390151.
The forcing proof rules out lower maximum for every binary vector.

No proper target period can rescue the original lexicographic rank.
A proper repetition must divide $\gcd(K,A)=6$, so its period would
be 17, 34 or 51. For periods 17 and 34, unit zero's three must be
at position two or three, but periodicity would then place a three
at position 36 or 71 respectively, neither allowed by any binary
choice. For period 51, unit ten's three is at position 34 or 35;
periodicity forces a three at position 85 or 86, again impossible.
All positions are zero based. Hence all 2160271 full-G binary
returns fail the original rank despite closing literally.

Allowing all local rotations removes that height contradiction.
Apply the least-height closure, then successively increase the
choices at indices 1, 11 and 21, applying closure after each.
The retained resulting word preserves all G=497 and has smaller
maximum. At G=91 the same operation, using only binary choices,
succeeds after increases at indices 2 and 34. The
[[theory/g0_cycles/L2537_monotone_height_edit_closure/evidence/_index|exact evidence]]
retains both sources, all choices and the literal full returns.
These are rational-source tests, not ordinary nontrivial cycles.

The full dictionary and height bounds thus produce a genuine
edit-and-extension operation. Nonvanishing after the conductor
filter, and coverage of arbitrary ordinary source words, remain
unproved. The G=497 failure rejects only its binary subdictionary.

The positive affine monotonicity argument is not an exclusion of
other multiplier cycles. On the ordinary 5x+1 control through 17,
the same-cell one-block targets 115, 151 and 511 all belong to the
cycle through 13. Their maximum is 83, above the source maximum
43, so the original-rank height test rejects each. The signed
3x controls and the offset-59 source are retained with their native
forcing. No unconditional nonempty filtered family is inferred for
any of these controls.
