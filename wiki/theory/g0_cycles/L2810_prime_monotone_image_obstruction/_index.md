---
name: theory/g0_cycles/L2810_prime_monotone_image_obstruction
desc: "The native prime-control cycle has no nonidentity positive integer aligned image with all exponents increased."
tags: []
sources: []
id: L2810
statement: |
  Let p=186793,d=13p and X be the positive native integer cycle of
  U_d(x)=(3x+d)/2^v_2(3x+d) with primitive word (1^12,2,3,7).
  If positive odd integers Y_i indexed modulo 15 satisfy
  U_d(Y_i)=Y_(i+1) and their actual exponents e'_i are at least the
  corresponding source exponents e_i, then Y_i=X_i for every i.
  Furthermore, no nonconstant such aligned cycle with every Y_i
  divisible by p and max(Y)<max(X) satisfies
  v_2(Y_i-Y_j)>=v_2(X_i-X_j) for all i,j, even without exponent
  monotonicity. Both assertions concern this native forcing-d source.
status: proved
tier: 0
depends_on: [L2392, L2808]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:38:48Z
---

# theory/g0_cycles/L2810_prime_monotone_image_obstruction

[[theory/g0_cycles/_index|..]]

***

**Standing.** Author-recorded proof with a complete finite graph reduction,
tier 0; no independent review or Lean warrant. The unit-normalized source
has denominator 13p and is not an ordinary integer cycle.

## Proof and finite reduction

The positive-forcing series comparison in
[[theory/g0_cycles/L2808_global_odd_commutant_rigidity/_index|L2808 supplies aligned strict contraction]]
if some exponent increases. If none increases, uniqueness of the literal
fixed point gives Y=X. In the strict case every Y_i<X_i, the actual target
period k divides 15, and the normalized cycle Y/d has reduced denominator
q' dividing d.

The order certificate in
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|L2392 restricts every p-retaining denominator dividing 13p]]:
ord_p(2)=46698 and 2^6228=3 modulo p. Thus its primitive total A' satisfies
A'=6228k modulo 46698. Positivity gives A'<22k. For 1<=k<15 the smallest
residue exceeds 22k; for k=15 it is 24. Therefore retaining p forces k=15,
A'=24, impossible when at least one aligned exponent increased from source
total 24. This uses the order part of L2392, not its dyadic-pair hypothesis.

Consequently every Y_i must be divisible by p. Set Z_i=Y_i/p. These are
positive odd integers of forcing 13, all strictly below max(X)/p. The entire
finite graph on odd integers 1<=z<11715 can therefore be inspected. Follow
z->oddpart(3z+13); an edge leaving this domain cannot belong to a cycle
wholly inside it. The complete list of cycles, classified by primitive
period and maximum, is

    (1,1), (1,13),
    (5,557), (5,653), (5,665), (5,761), (5,797), (5,905), (5,1121),
    (15,1853).

For each cycle inspect every rotation, repeating it to length 15. None has
all exponents at least (1^12,2,3,7). The constants fail at source exponent
7. This proves the first assertion. For the second assertion the same
complete list applies directly. Every rotation of every nonconstant cycle
violates the displayed pairwise metric inequality. Constants are excluded
by its nonconstancy hypothesis.

The [[research/g0_cycles/nonaffine_words/integer_codes/evidence/_index|exact evidence]]
reconstructs the entire graph, checks all alignments and the modular order
certificate, and exits nonzero on any failed obligation. The proof reduces
the infinite first assertion to that finite domain. This domain is not a
bound on arbitrary transient trajectories.

## Roadmap

The stated native-control obstruction is proved at author standing. It
does not exclude ordinary source-only constructors, same-denominator
nonmonotone changes, or delayed maps such as
[[theory/g0_cycles/L2809_delayed_integer_cycle_compiler/_index|L2809's eight-bit repair]].
