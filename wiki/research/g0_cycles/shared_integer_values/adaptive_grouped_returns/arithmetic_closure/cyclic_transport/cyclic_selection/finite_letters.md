---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/finite_letters
desc: "Two localized charts close every cyclic concatenation of a and 0a for a in 5,6,7, with full denominator admission."
created: 2026-10-29T17:40:00Z
updated: 2026-10-29T17:40:00Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/finite_letters

All arguments and finite checks here are author-recorded, without independent
review. Use [the source hypotheses](_index.md) and set

H(X)=(15709X-10118)/19683,
    M(X)=(15709X+5434)/2187.

The following are exact affine identities:

| Input | a | Output | Target binary word |
| --- | --- | --- | --- |
| H | 0 | M | 10101111 |
| H | 5 | H | 1111110101100 |
| H | 6 | H | 11111110101001 |
| H | 7 | H | 111111110100011 |
| M | 5 | H | 1110010101100 |
| M | 6 | H | 11100110101001 |
| M | 7 | H | 111001110100011 |

**Proved:** every cyclic concatenation of a and 0a with a in{5,6,7} is
covered. H-to-M increases the slope by 3^2; M-to-H pays precisely those
two extra target odd steps. Every closed walk has target totals K,E.
Both charts exceed two on X>=131 and have coefficients in Z[1/3].
Full affine closure intersects that ring with D^(-1)Z, admitting an
integer target on an ordinary source. The specified binary word is then
literal by the [companion parity argument](companions.md). Positivity holds throughout, and
the target has odd period at most K<2K. This excludes the indicated
ordinary least-period source language. It does not exclude its rational
calibrations after their denominators have been cleared to another forcing.

[The exact replay](evidence/main.py) checks each row and constructs a complete calibration
withN61,K417,E661. Its deterministic word is

    for i=0..30:
      a_i=6 if floor (18(i+1)/31)>floor (18i/31), else5;
      append0 before a_i except at i=0.

There are13 fives,18 sixes and 30 zeros. The physical cycle has 834 distinct
odd values, minimum floor 460, and

    gcd(C,D)=43,
    v43(D)=v43(C)=1, v43((C+D)/258)=0.

The reduced denominator has 652 bits. H gives a literal661-step target
with 417 ones,661 distinct values, minimum floor 653, and exactly the
same reduced denominator. All nine previously named charts G,A,B,J,U,V,W,Z,Q
fail one-lap return at every phase of this calibration. This checks a
repair of that finite family; no assertion that every older filed language
has been independently compared is needed.

The boundary of this component is explicit. H on 1 or4 leaves it; M on 0 leaves
it, as does H on 8. H(-1)=-8609/6561 enters the negative -5,-7,-10
cycle rather than the -1 basin. Thus the universal-lock theorem cannot
apply. H has no one-lap return at any phase of either the unresolved61
or179 calibration, nor at the other five retained input words checked
by the script. Those are failures of this fixed component on rational
tests, not refutations of an ordinary-integer-conditioned supplier.

The assertion that no localized chart crosses an isolated zero is false. This is a concrete repair beyond
that inference. Its two-state language leaves the uniform actual-source supplier open.

## Exact finite discovery reduction

To find a chart looping on 5 and on 05, enumerate binary target numerators
with respective (ones,steps)=(9,13),(13,21). For source rows (C_1,D_1)
and (C_2,D_2), solve alpha C_j+beta D_j=u_j by Cramer's rule.
The determinant is 86791755474, with part prime to 3 equal to 18146.
Both Cramer numerators must vanish modulo 18146, permitting a residue
join instead of a quadratic pair search. This is a complete finite search
method with no coefficient bound. The seven explicit checked rows above
are sufficient evidence for the construction; no catalog count or discovery
output is required as a premise.
