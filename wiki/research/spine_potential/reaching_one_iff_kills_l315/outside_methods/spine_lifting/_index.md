---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting
desc: |
  Adaptive inverse words on a long odd run admit a signed integer shadow.
  A height allowance localizes every smaller join to an early forward
  prefix. Ternary-unit pd controls defeat every fixed extra-depth budget;
  whole-H1 selection of a smaller original seed remains open.
tags: []
sources: []
created: 2026-10-21T17:25:00Z
updated: 2026-10-21T17:44:05Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting/inverse_weights|inverse_weights]]: A positive inverse-tree superharmonic weight cannot be uniformly
comparable to any fixed power of ordinary height for the proposed
transfer operator. A singular or source-conditioned replacement
still needs a smaller-predecessor implication.

***

## Target and consumer

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K proof sketch]]:

```text
E: no positive natural shortcut seed satisfies H1.
d_t=v2(T^t(n)+1),
pd(t) iff for every j>=0, 3d_(t+j)<=3d_t+2j,
H1(n) iff for every V there is N_V such that
         t>=N_V and pd(t) imply d_t>V.
```

The shortcut map is `T(z)=(3z+1)/2` for odd `z` and `T(z)=z/2`
for even `z`. Let `U(z)=(3z+1)/2^v2(3z+1)` on positive odd integers.
The
[[theory/g1_tower/L601_tape_infinitude_form/_index|natural-realizer argument in L601]]
and the
[[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687 bridge]]
retain their tier-0 standing. They identify E with L527 without assuming
the open keyhole iff. This reformulation creates no slack in the target.

If E fails, take the least positive H1 seed `n`. It is odd and exceeds
one: an even seed has a smaller successor with the same eventual H1
property, and the cycle through one does not satisfy H1. Every later
state is at least `n`, again by minimality. H1 and the natural-realizer
argument supply arbitrarily deep pd states on this same orbit.

At such an odd state `y`, choose `1<=D<v2(y+1)` and set `x=T^D(y)`.
All `D` transitions are odd with accelerated exponent one. An actual
inverse odd path from `x` to `0<m<n` would give `m` the same complete
future and hence H1, contradicting minimality. The target bound is the
original `n`, even if `y` is much larger.

## Construction and exact source test

The attempted operation distributes ternary residue corrections across
the long run, permits changes of exponent parity, and allows the inverse
length to vary. For an odd ternary unit `z`, choose `e` in `{1,2}` with
`2^e z=1 mod3`. Each

```text
P_b(z)=(2^e 4^b z-1)/3,   b>=0,
```

is a positive odd predecessor. The parity choice is recomputed at the
next state. The elementary identity

```text
v3(4^h-1)=1+v3(h),
v3(P_b(z)-P_c(z))=v3(b-c)   for b!=c
```

shows that `b mod3^a` maps bijectively to `P_b(z) mod3^a`. A residue
correction therefore exists, but its least exponent parameter can be
`3^a-1`. A predecessor divisible by three cannot be an internal vertex
of a further inverse path.

Keith Conrad's
[A Multivariable Hensel's Lemma](https://kconrad.math.uconn.edu/blurbs/gradnumthy/multivarhensel.pdf),
Theorems 2.1 and 3.3, was checked at its derivative and Jacobian
hypotheses; the reduction proof of Theorem 2.1 was also inspected.
These are existence statements for polynomial roots in a complete
nonarchimedean setting. They supply no bound on a positive ordinary
integer exponent or on the resulting real height. Replacing `4^b` by
a free unit loses that exponent restriction. No Hensel theorem is
imported into the argument below.

The proposed gain was that many available correction sites might reduce
the ordinary height cost. The decisive arithmetic test must therefore
bound the complete predecessor, including its carry. For a word with
`K` accelerated steps, exponents `a_i` in forward order, and
`A_i=sum_(j<=i)a_j`, the required inequality is

```text
0 < 2^(A_K) x-C < 3^K n,
C=sum_(i=1)^K 3^(K-i) 2^(A_(i-1)),
3^K divides 2^(A_K) x-C.
```

The literal positive carry `C` is retained. Neither residue access nor
homogeneous slope contraction alone is substituted for this inequality.

## Held operation: localize every join within its height allowance

[[theory/g1_tower/L832_inverse_spine_localization/_index|L832]]
gives an exact operation on every actual inverse word. For odd
`3<=N<=y`, write

```text
J_k(z;N)={positive odd m<N : U^k(m)=z},
r0=min{r>=0 : 3^r(N-1)>=2^r(y+1)},
H_s=max({0} union {h>=1 : 3*2^(2h+s)<2*3^(h+s)}).
```

Then `J_k(x;N)` is empty for `k<D+r0`. For `r>=r0` and `s>=r-r0`,

```text
J_(D+r)(x;N)
  = union_(0<=h<=min(D,H_s)) J_(h+r)(T^h(y);N).          (1)
```

Here `H_0=H_1=0`, and `2H_s<3(s-1)` for `s>=2`. Thus a fixed
excess over the necessary height cost allows a departure only within a
bounded forward prefix, regardless of the length of the available run.
This is equality of the actual predecessor sets, not only a necessary
congruence or an estimate averaged over residues.

The proof writes `y=2^D u-1`, with `u` positive even. For the first
`D` inverse steps, let `B_i` be the cumulative inverse exponent and
`S_i=B_i-i`. The exact signed shadow is

```text
z_i=2^(B_i) 3^(D-i)u-q_i,
q_0=1,   q_i=(2^(b_i)q_(i-1)+1)/3,
eta_i=2^(S_i)-q_i>=0.
```

The actual integer guards make the `q_i` positive odd integers.
After the first departure from exponent one, they exceed one and are
distinct: the deterministic map `(3q-1)/2^v2(3q-1)` takes them
back to its fixed point one. No conjecture about that negative map is
used. If `h` steps remain through the end of the known spine and
`S=S_D`, the product identity and original target bound give

```text
2^S >= 3(4/3)^h,
z_D=2^S y+eta_D,   1<=eta_D<2^S,
2^r(2^S y+2)<=3^r(N-1).
```

Together with minimality of `r0`, these prove (1). Large intermediate
values and all changes of exponent parity are permitted.

For example, `y=N=111`, `D=2`, `x=251` has the inverse word

```text
(1,3,2,1,1,1,2,1,1)
251,167,445,593,395,263,175,233,155,103.
```

It reaches `103<111`; its signed shadows through the first two
steps are `1,3`. With `D=3`, `x=377`, the same construction merely
adds an initial exponent-one step. Both joins reduce to the same
eight-step inverse path from `T(111)=167`. The evidence checks that
`111` is actually pd against its entire terminating future. This
example illustrates a usable reduction, not a natural H1 source.

## Decisive failure of a finite-profile extra-depth supplier

L832 also proves the independent necessary condition

```text
r > max(v3(y),v3(y-1))                                (2)
```

for any smaller join of length `D+r`. This holds at every exponent
cost. The second anchor matters: every later odd state on an actual
accelerated orbit is a ternary unit, so the first anchor alone would
not test that source class.

For the unit anchor, suppose `3^r|(y-1)` and write

```text
z_D=2^S(y-1)+beta,   beta=2^S+eta_D<2^(S+1).
```

The remaining inverse word transports integrally to a positive odd
inverse path from `beta`, with final value `e`. The positive carry
forces its height multiplier to exceed `2^S e/beta`. If `beta>1`,
then `e>=3`, since the actual positive map fixes one; the multiplier
exceeds `3/2`. If `beta=1`, it exceeds one. In both cases the actual
predecessor is greater than `y`. This argument checks stagewise
integrality before using positivity.

Fix any finite parity word beginning with one and containing at least
three ones. Its finite pd profile is the suffix-maximum profile of its
run depths. The
[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_index|ternary-prescribed completion of L830]]
realizes that word with its exact finite pd profile, certified against
every later state, while also imposing `y=1 mod3^A` for arbitrary
`A`. In particular, take successive runs of depths `d,d+1,...` with
one separating zero, where `d>=3`. Each run start is pd, and the
number and depths of these certified starts can be arbitrarily large.

Choose `N=y>=5`, so `r0=1`, and choose `A>=s+1`. Condition (2)
then forbids every smaller join with `r<=r0+s`. Consequently no
allowance `s` depending only on this fixed finite pd profile can
ensure a smaller join. The conclusion remains valid even with the
most permissive target `N=y`; a smaller original target only makes
the height requirement stricter.

These seeds vary with the prescribed word and residue precision.
Their full-future certification of finitely many pd decisions is
not the statement that they satisfy H1. Neither the finite examples
nor (2) refute a selector that uses the entire H1 tail.

## Proof sketch, post-mortem and remaining obligation

1. A least positive H1 seed supplies actual long odd runs and an
   original target `N=n`. This uses the held natural-realizer interface,
   with its tier-0 qualification.
2. Ternary correction is available at each admissible inverse step.
   Its finite residue range is proved, but it carries an ordinary
   exponent cost.
3. L832 strips the redundant known spine from every join in a specified
   height allowance. The exact signed shadow retains the positive carrier
   and all integrality guards.
4. The proposed fixed extra-depth allowance from long runs or a finite
   certified pd profile is false, even on ternary units, by (2) and L830.
5. No implication from the full H1 hypothesis to a successful variable
   allowance, endpoint or inverse word is proved. The required output is
   still an actual `m<n` sharing the same complete future.

The failed idea treated many spine positions as cheap independent
correction opportunities. The shadow product shows that a departure
pays ordinary height throughout the remaining spine. The unit-anchor
controls also force unbounded extra depth while preserving any specified
finite profile. Increasing the run length or invoking a p-adic lifting
theorem does not repair that supplier.

The arithmetic operation survives as a precise reduction of a bounded
inverse problem. A renewed attack on this route needs a genuinely
whole-H1 law coupling its residue choices and extra depth to the
original-seed height window. Merely postulating that law restates the
smaller-join target. No such law is currently supplied; a different
global arithmetic mechanism remains necessary unless one is constructed.

The separate
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting/inverse_weights|inverse-tree weight test]]
screens one such alternative. For its stated positive transfer operator,
no superharmonic weight uniformly comparable to any fixed power of ordinary
height exists. A singular or genuinely source-conditioned replacement
remains unbuilt, as does its implication to a smaller predecessor.

No G1-K exclusion, keyhole conjunct, iff, or Collatz resolution follows.
The keyhole's two signs and endpoints `{0,1}` remain intact; these odd
step counts are not keyhole ladder indices, and this operation makes
no substitution of NatKR/EZ for L568 Read.

## Evidence and standing

The
[[theory/g1_tower/L832_inverse_spine_localization/evidence/_index|rerunnable evidence]]
compares complete inverse searches with forward iteration, checks both
anchor barriers and the literal successful joins, and replays eight
ternary-prescribed natural controls with entire-future pd certificates.
The universal conclusions come from the proofs. L832, the composition
with L830, and this source application are author-recorded by Plasma AI
at tier 0; no independent verification or formalization is asserted.
