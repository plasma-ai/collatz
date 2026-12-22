---
name: theory/spine_potential/paid_excursion/L14117_joint_digit_profiles_and_primitive_rank
desc: |
  A score based on binary and ternary word frequencies
  cannot gain one per primitive edge under any logarithmic
  upper bound. This permits growing word widths and
  arbitrary corrections at matched residues and valuations.
tags: []
sources: []
id: L14117
statement: |
  On x=4k-1, m=floor(log_2 k), take a real score
  F(x)=m Phi_m(U(k))+H(k mod M,v_2 k,v_3 k)+o(m).
  U lists empirical word distributions in bases two
  and three on finitely many fixed positive-slope integer
  affine readings of k. Allow widths with maximum alphabet
  size o(m). Require uniform equicontinuity at the uniform
  profiles in maximum total variation. M and H are fixed.
  If for some fixed h>=1 the score gains at least h on
  every h-edge path of L9003 within this chart, then
  Phi_m(uniform) tends to positive infinity. Thus no
  logarithmic upper bound holds. On just the literal
  branches 1 and 110 in this chart the sharp lower bound
  on liminf Phi_m(uniform) is 1/log_2(9/8). The rank
  D(x) of L9003 itself has no such representation.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L9003]
created: 2026-12-19T12:19:01Z
updated: 2026-12-19T12:19:01Z
---

# theory/spine_potential/paid_excursion/L14117_joint_digit_profiles_and_primitive_rank

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L14117_joint_digit_profiles_and_primitive_rank/_proof|_proof]]: Repeat primitive words of small positive log growth.
Match the endpoint valuations while making both sets
of empirical frequencies approach the uniform laws.

***

Counting digit words in two bases can miss an entire
chain of primitive edges. The obstruction persists for
arbitrarily small positive logarithmic growth per edge.

## Scores

Use the primitive edges of [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003]].
Under the positive shortcut map $T(2u)=u$, $T(2u+1)=3u+2$,
a nonempty actual parity word of length $d$ with $j$ ones
gives one such edge when $3^j/2^d>1$ and each nonempty
proper prefix has strictly larger multiplier. Restrict
the edge endpoints to $x=4k-1$ with $k$ a positive integer.
Intermediate shortcut sites within an edge are unrestricted.

Take $m=\lfloor\log_2 k\rfloor$. Fix finitely many readings
$ck+t$ with $c,t$ integers, $c>0$. In either base $b=2,3$
read the canonical numeral of each, for sufficiently large
$k$. On shell $m$ choose any finite list of positive widths
$\ell$ per reading and base. Require $\max b^\ell=o(m)$,
taking the maximum with 1. For each width take the empirical
distribution of overlapping length $\ell$ words over all
positions in the numeral. Write $U(k)$ for the list of
these distributions and $U_m^*$ for the corresponding list
of uniform laws.

Consider a real score with
$$
 F(4k-1)=m\Phi_m(U(k))+H(k\bmod M,v_2(k),v_3(k))+o(m).
$$
Here $M\ge1$ is fixed, $v_b$ is prime valuation, and $H$
is an arbitrary fixed real function. The remainder is
uniform on each shell. The functions $\Phi_m$ may change
with the shell. Require uniform equicontinuity at the
uniform profiles, meaning that
$\Phi_m(U)-\Lambda_m=o(1)$ whenever the maximum total
variation distance over the list from $U_m^*$ tends to
zero, where $\Lambda_m=\Phi_m(U_m^*)$. Allow arbitrary
joint dependence on these separate distributions.
There is no boundedness assumption on $\Lambda_m$.

## Obstruction

Fix an integer $h\ge1$. Suppose $F$ gains at least $h$
between the endpoints of **every** path of $h$ primitive
edges in this chart. Then $\Lambda_m\to+\infty$. In
particular no estimate $F(x)\le C\log_2 x+O(1)$ can hold
for a finite $C$. The primitive predecessor rank $D(x)$
of L9003 itself has no representation of this form, even
without assuming a height bound for it.

When the gain is required only for the two branches
$1$ and $110$ within the chart, the sharp conclusion is
$\liminf_m\Lambda_m\ge1/\log_2(9/8)$. These are the branches
of [[theory/spine_potential/record_incidence/L8723_positive_path_exclusion/_index|L8723]]
in the variable $k$.

The target [[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|L9005]]
would follow from an appropriate bounded-below score on
**all** positive integers with gain as above and upper
bound $\log_{8/5}(x+1)+O(1)$, by counting full groups of
$h$ edges. Its least endpoint estimate remains open.
So does the use of ordered carries or discontinuous tests
outside the continuity hypothesis.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency role.** L9003 defines primitive edges and
gives the gain of the rank. For comparison, the single
binary register of [[theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity/_index|L9014]]
satisfies a pointwise rigidity conclusion. The joint
frequency argument here needs typical profiles only at
two endpoints of a common path.

## How to verify

Check literal admission and the two endpoint valuations.
After the affine readings retain the fixed divisor in the
period lengths. Take the large shell limit before varying
the primitive word.

## Roadmap

- [x] Test simultaneous binary and ternary frequency scores.
- [ ] Decide the height price of the actual predecessor rank.
