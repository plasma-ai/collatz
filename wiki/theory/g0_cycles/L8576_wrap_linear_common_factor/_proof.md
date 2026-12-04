---
name: theory/g0_cycles/L8576_wrap_linear_common_factor/_proof
desc: "After coefficient-content removal, wrap polynomials have at most one simple rational nonzero common root."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8576_wrap_linear_common_factor/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

Let a once-unrolled support arc contain exactly one closing row with formal
divisor Q. Its other exponents belong to {1,3}; its length is L. Keep the
realized height offsets, so pre-drop weights are dyadic constants and post-drop
weights are Q times dyadic constants. Clear common powers of two. For the raw
canonical vector, retain the WHOLE identity

    Q T_raw = R(Q) X + C(Q).

Remove the polynomial common content of its coefficient vector before
classifying the gcd of R and C. Equal-height presentations can otherwise
supply a spurious common factor that actual primitive division removes.
The reduced R,C have degree at most two and rational dyadic coefficients
of logarithmic height O(L). Evaluation here requires a nonzero raw coefficient vector. If all three actual weights coincide, the fallback is a different vector and is outside this wrap claim. In the short-wrap application L<k/8192, the large actual drop separates pre-drop and post-drop heights, so that excluded fallback cannot occur.

**Proved.** After powers of Q, the reduced gcd has degree at most one. Its
only possible nonzero root is a rational number of logarithmic height O(L),
specified explicitly below. Thus a new quadratic exceptional factor is
impossible. This does NOT prove that the remaining linear factor is absent.

For two pre-drop labels, take the first state to be X and write the next
and last states as

    y=pX+b,       z=(q y+c)/Q+a,

where p,q,b,c are positive dyadic rationals and a>=0. Here p=3^n/2^S is
not one. The determinant of the three rows of constant, homogeneous and
affine data, after its Q denominator is removed, is

    Delta(Q) = [b+(p-1)a] Q + (p-1)c-bq.             (WR1)

If p>1 its Q coefficient is positive. If p<1 its constant coefficient is
negative. Hence Delta is not the zero polynomial. Every nonzero common root
of R,C is a root of Delta, unless the entire coefficient vector vanishes
there; that latter possibility was removed as polynomial content.

For one pre-drop and two post-drop labels, write

    y=(pX+b)/Q+c,       z=r y+d,

where p,b,r,d>0 and c>=0. Now r!=1, and the determinant numerator, up to a
nonzero factor, is

    Delta(Q) = [(1-r)c-d] Q + (1-r)b+pd.             (WR2)

If r<1 its constant coefficient is positive; if r>1 its Q coefficient is
negative. It again is not identically zero. Pair-reduced cases are simpler:
the difference of two literal affine maps cannot have both leading and
constant coefficients zero at a nonzero parameter unless their shared
coefficient content accounts for it. They may also be checked directly
instead of invoking the three-active determinant argument.

For multiplicity, use the adjugate of the 3 by 3 matrix with rows 1, slopes,
and affine constants. It expresses Delta times each coefficient as a
polynomial combination of R,C after harmless powers of Q. The reduced
coefficient vector has polynomial gcd one. Its entries have degree at most
one, so a Bezout combination of those entries is one, with coefficient
heights O(L). Consequently the gcd of R,C away from Q divides the nonzero
linear Delta, including multiplicity. All determinants and Bezout expressions
have bounded degree; their logarithmic heights are O(L).

If the rational root a/b of Delta (in lowest terms) is not a common root of
R,C, an ordinary resultant gives

    min(v3(R(2^k)),v3(C(2^k))) <= C_0(L+1).

If it is a common root, division by bQ-a and a resultant for the remaining
polynomials instead give

    min(v3(R(2^k)),v3(C(2^k)))
       <= C_0(L+1)+v3(b*2^k-a).                     (WR3)

If one reduced polynomial is zero, use the nonzero one: the same gcd
divisibility and degree bound apply. Both cannot be zero, since Delta is
nonzero and the coefficient vector is nonzero. Clearing dyadic denominators
does not change ternary valuations. Actual primitive division only subtracts
the common coefficient valuation. The formal content, whose coefficients
are dyadic here, is part of that actual coefficient content at evaluation.
Thus WR3 bounds the primitive joint content too, up to the displayed O(L)
coefficient-clearing allowance. It never treats an unremoved raw factor as
a primitive obstruction.

If a/b is not a ternary unit, the final valuation is zero. If it is
epsilon*2^j, epsilon=+/-1, |j|=O(L), the elementary formulas for
v3(2^n-1) and v3(2^n+1) bound it by O(1+log(k+L+2)). In the short-wrap
application k exceeds a sufficiently large multiple of L; the exceptional
evaluation 2^k=a/b is then absent. Therefore ST follows from the following
weaker classification than the original coprimality proposal:

    [WR-OPEN] A common nonzero root for a realized UOD height recipe
    is either not a ternary unit, or is a signed power of two.

This classification remains unproved. No bound for approximation of an
arbitrary rational ternary unit by 2^k is assumed. Positivity alone in WR1
and WR2 proves that the determinant is nonzero, not WR-OPEN.

### First tests and their precise scope

evidence/util/wrap_roots.py checks 23,260 positive affine local arcs: all words of
length at most eight whose nonclosing exponents are 1 or 3, with every
internal middle label and closing position, and 12,000 additional random
arcs through length 80. It checks the unique determinant root against the
actual canonical coefficient vector at sampled exact large positive rational
starting states in the limiting mantissa intervals. These local arcs are a
larger family than UOD; no odd-cycle membership of the sampled starting
states is asserted. The test does not assert that every such arc extends
to a UOD cycle, or that every finite-height recipe was enumerated.

There is no noncontent common root in this test; 53 root occurrences are
removed as coefficient content. Dropping the realized-height constraint
finds four presentations with a genuine factor Q-8. For example the local
word (3,3,k,3), labels (0,2,4), has formal weights (1,1/8,Q/4096) and common
root 8. The two pre-drop states have slope ratio 9/64, so the weight ratio
1/8 has the wrong direction for their actual heights. This is a counterexample
to unrestricted coprimality, not to WR-OPEN or the realized-height claim.
The full actual-source test on the two retained literal words retains its separate 26,496 cases.
