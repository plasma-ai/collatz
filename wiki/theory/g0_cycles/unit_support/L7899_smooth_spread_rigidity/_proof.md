---
name: theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity/_proof
desc: |
  A periodic valuation argument fixes the normalized denominator and converts a bounded spread into exact equality.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity/_proof

***

Use the notation of the statement. By
[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_index|L7897's boundary interval]],
every normalized boundary lies in $[0,H]$. Substitution in the affine
block equation gives

\[
 X t_{j+1}=Yt_j+(X-Y)c_{u_j}.
\]

## The denominator on a periodic orbit

Let $p\mid X$. If $v_p(t_j)<0$, then $p\nmid Y$ makes the first
term on the right have negative valuation while the second is integral.
Consequently $v_p(t_{j+1})=v_p(t_j)-v_p(X)$, and the same decrease
continues forever. This contradicts periodicity. If $p\mid Y$, apply
the same argument backward using

\[
 Yt_j=Xt_{j+1}-(X-Y)c_{u_j}.
\]

Thus denominators have no prime factor in $XY$. At any other prime,
negative valuation is unchanged by a forward or backward step. The
reduced denominator is therefore one fixed integer $r$ on the entire
periodic boundary orbit. The expression for $t$ in terms of an ordinary
integer $n$ shows $r\mid |qg|$.

Removing all factors supported on $XY$ gives

\[
 r\le\frac{|q|g}{q_sg_s},\qquad
 rH\le\frac{|q|}{q_s}\frac{R}{g_s}.
\]

Write $t_j=a_j/r$. Then $0\le a_j\le rH$ and

\[
 X(a_{j+1}-rc_{u_j})=Y(a_j-rc_{u_j}).
\]

The first difference is divisible by $Y$, the second by $X$, and both
have absolute value at most $rH$. If the effective spread is less than
$\max(X,Y)$, the difference divisible by the larger factor is zero.
Hence both are zero. All boundaries are fixed by their chosen blocks.
Ordinary determinism forces the same word at every boundary.

The integer input is essential: a rational word need not have a
normalized denominator dividing $qg$. Clearing the source denominator
enlarges $q$, and this factor must remain in the criterion.

## Variable windows

Suppose all blocks have fixed prefix $P$, fixed suffix $S$, and variable
middle words $U$ of one budget $(l,e)$. Affine concatenation gives

\[
 C_{PUS}-C_{PVS}=X_PY_S(C_U-C_V).
\]

The common factor $X_PY_S$ is supported on primes dividing $XY$.
For a unit offset the effective spread is therefore at most the spread
of the middle numerators. By L7897's numerator bound this is strictly
less than $2^e m^l$. The half-budget assumptions imply

\[
 2^e m^l\le\sqrt{XY}\le\max(X,Y).
\]

The rigidity criterion applies. If every middle word is identical, the
single-block conclusion is immediate without introducing $g$.

## Controls and limitations

Using one whole source word as prefix and its rotations as the variable
half-window preserves the fixed boundaries $5,17$ for the negative-unit
controls and $13,17$ for the multiplier-five controls. For $(1,1,1,4)$
the unit graph is empty and the offset-$47$ graph retains boundary $65$.
Every listed ordinary equation is checked exactly.

For $u=(1,2,2)$ and $v=(2,2,1)$, the blocks $uu,uv$ have unit effective
spread $7<1024$ and no ordinary cycle. At offset $517135$, they
alternate on $2837573,2705413$; the effective spread is $3619945$.
This counterexample preserves the unit hypothesis of the corollary.

Conversely, all 30 permutations of $(1,1,1,1,2,4)$ have unit effective
spread $2501>1024$, yet their graph has no candidate boundary. Failure
of the sufficient inequality is not a constructor. These controls do not
decide a premise asserting an unknown nontrivial positive unit source.

**Verification record.** Author proof and exact finite checks only.
The argument uses no external counting or S-unit theorem.
