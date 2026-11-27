---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/occurrence
title: Arithmetic contact and finite positive occurrence
desc: |
  A nonliteral positive witness, coherent neutral-tail tests, and the exact boundary of the occurrence argument.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Arithmetic contact and finite positive occurrence

***

Use the coordinates of [[theory/g2_divergence/L4000_complete_seed_pullback/_index|complete original-seed pullback]].
If the histories $p=p_1x,q=q_1x$ share suffix $x$, affine composition
gives, with $R(y)=E(y)/2^{|y|}$,

\[
c=\min(O_t,O(x)+v_3(R(p_1)-R(q_1))).
\]

The final valuation can be large without literal contact. For $p=1^r$,
$k=2\cdot3^{r-1}$, and $w=1^{2k}0^k$, the common suffix of $p,pw$
is empty, while $E(w)=2^{2k}(2^k-1)$ has three-valuation $r$.
Indeed $v_3(2^{2\cdot3^{r-1}}-1)=r$: the initial valuation is one,
and cubing a number congruent to one modulo three adds exactly one.
The word expands because $3^{2k}>2^{3k}$. This proves unbounded
nonliteral arithmetic contact, without claiming useful surplus for these
long words.

## A short ordinary positive witness

Take $p=1^9$, $w=1^{16}00010110100010000$, and follow with zero.
The exact data are

\[
|w|=33,\quad O_w=21,\quad A_w=1870418611,\quad
E_w=9029615616=7\cdot3^9\cdot2^{16},\quad g_w=1.
\]

At the positive seed $z_0=2822967918592$, equivalently
$x_0=2822967918591$, the literal trajectory has

\[
z_9=108524370198528,\qquad z_{42}=132155050920525.
\]

Complete division by $3^9$ leaves the primitive pair
$(1870418611,234881024)$, height $2105299635$, exact precision $42$,
and surplus $11.0286\ldots$. The common suffix is empty and the evaluation
is nonzero. The seed is much larger than $2^{11.0286\ldots}$, consistent
with the integer consumer. This fixture makes no pd or divergence claim.

A finite breadth-first synthesis modulo $3^r$, starting with the zero
branch from zero and ending with a zero branch back to zero, gives shortest
lengths $2,6,9,10,12,15,16,17,17,19$ for $r=1,\ldots,10$.
Leading ones make each synthesized word expand without changing its
normalized deposit. These are finite searches, not a linear bound or
an occurrence theorem. Their complete constructors are in the evidence.

## Neutral-tail fixtures

[[theory/g2_divergence/L4302_neutral_tail_arithmetic_supplier/_index|The coherent infinite construction]]
has its own proof; these finite tests check the formulas and realizability.
Each listed prefix uses the prescribed de Bruijn filler, neutral zero tail,
and following bits $000110$. Every literal branch, complete gcd and exact
first mismatch is checked.

| Prefix | t | O_t | Neutral zeros | M=s | c | g_w | Surplus |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 110 | 3 | 2 | 6 | 100 | 2 | 1 | -2.97515 |
| 110110 | 6 | 4 | 54 | 525 | 4 | 1 | 0.33193 |
| 1110110 | 7 | 5 | 162 | 1521 | 5 | 1 | 1.34839 |
| $(110)^3$ | 9 | 6 | 486 | 4316 | 6 | 1 | 3.18939 |
| $(110)^4$ | 12 | 8 | 4374 | 38505 | 8 | 1 | 6.06314 |

All rows have immediate forward mismatch and zero matched odd suffix.
They are different finite positive lifts. The first two also certify both
actual pd endpoints: direct cone checks stop at offsets $162,153,732,611$,
when $3\operatorname{bitlength}(z_j)\le2j+3d_0$. Thereafter
$z_{j+k}\le(3/2)^kz_j$ proves the cone forever. To see the sufficient
margin explicitly, $\log_2(3/2)<5/8$; writing $k=8a+r$, $0\le r<8$,
gives a depth bound at most $\operatorname{bitlength}(z_j)+5a+\lfloor5r/8\rfloor$,
and $3\lfloor5r/8\rfloor\le2r$. The proof uses no convergence assumption.

Exact positive-cone reconstruction at precision $100,525$ gives surpluses
$51.13346\ldots,261.57382\ldots$. These outperform the selected return
forms on those inputs; the [cone theorem](lattice_scope.md) explains why
no universal nonintegrality conclusion follows from finite reconstruction.

## Where literal backward coding does hold

For unit-gap blocks $B_d(z)=(3^dz+2^d)/2^{d+1}$, $d\ge1$, every
three-integral image is two modulo three. For two such inputs and $d<e$,
$v_3(B_d(u)-B_e(v))=d$; at equal $d$ it is $d+v_3(u-v)$.
This follows by subtracting the common constant $1/2$. Matching blocks
add their odd counts until the first run-length mismatch, or until a finite
history reaches its boundary. It provides no past beyond that boundary.

For longer zero gaps,

\[
B_{d,f}(z)=1-2^{-f}+3^d2^{-d-f}z,
\]

and different constants permit arithmetic cancellation. The neutral-tail
construction uses precisely this possibility. A unit-gap tape in $110,1110$
is formally divergent and H2 but omits the long zero tails, so formal
H2+DIV* does not force this particular construction. The integer-conditioned
occurrence question remains unknown.
