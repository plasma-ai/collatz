---
name: research/g0_cycles/recursive_denominator_targets/signed_tails
desc: "Whole-gcd height transport, legal tail maximization and the open ordinary selector."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# research/g0_cycles/recursive_denominator_targets/signed_tails

***

For a binary source e at its minimum rotation let B_i=sum_(j<i)e_j and
W_i=3^(K-1-i)2^B_i. Take cyclic nonnegative integer heights H, put
f_i=e_i+H_(i+1)-H_i and require f_i>=1. The totals K,A,D agree,
and B'_i=B_i+H_i-H_0. Therefore

    2^H_0(N(f)-N(e))=C=sum_i W_i(2^H_i-2^H_0).

With G=gcd(N(e),D), admission modulo the entire G is exactly G|C.
A smaller starting value is exactly C<0. Extra gcd factors still need
checking against full D. For binary e, a nonbinary f has fewer occupied
excess-unit columns and hence fewer blocks. Reduce the source first and
restore repeated presentations after constructing its target.

## Two profile families

Fix H_0=1. A one-pulse profile chooses 1<=q<=K-3 with e_q=2,
sets H_q=2, and leaves other heights through q+1 equal to one.
For i>=q+2 put H_i=1-V_i with V_i in {0,1}. Every transition must
stay literal: a change V_i=0 to V_(i+1)=1 requires e_i>=2. Include
the cyclic terminal transition. Then

    C=2W_q-Q, Q=sum_(i>=q+2) V_i W_i.

Admission and decrease require Q=2W_q modulo G and Q>2W_q.
A zero-pulse profile has no height two and allows V_i starting at i=1,
with V_0=0; it requires Q=0 modulo G and Q>0. In both cases some
f_i must be at least three.

A dynamic program keeps (last bit, residue modulo G, nonbinary flag).
For each state it retains the largest exact Q and a witness bitmask.
Future legal choices and weight increments depend only on that state,
so this is complete for the final residue, strict inequality and nonbinary
condition. Recompute the full target and gcd. If a maximal representative
gains a gcd factor, no absence of a smaller exact-gcd representative is
inferred. At an ordinary source G=D this extra-factor issue disappears.

## Exact first tests

The [[theory/g0_cycles/L9039_finite_recursive_gcd_targets/_index|206 retained
classes]] have 188 one-pulse targets and 18 zero-pulse repairs, with exact
gcd and original primitive-rank decrease. The first repair is 122->113,
H=(1,1,0), N=23,N_t=19,D=5. Boundary 22 is outside A<2K.

The complete residual source with two-run lengths (1,2,3,3,4,3,4) has
K=34,A=54,N=86070024323609185,D=1337216809815415,g=5.
All five scalar maps in the limitations account fail at every rotation.
The one-pulse profile succeeds at q=2 with

    H=(1,1,2,1,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0),
    2W_q=4941387170271576, Q=66160965407885056,
    C=-61219578237613480, N_t=55460235204802445.

It keeps gcd five and changes primitive rank (20,20) to (20,19).
Double and triple presentations are also retained. This repairs a rational
first test, not an ordinary countercycle.

## Remaining supplier

The [[theory/g0_cycles/L9040_ordinary_signed_tail_selector/_index|ordinary
selector]] is open. Most primitive tested sources have G much smaller
than D; their successes give no residue-coverage theorem at G=D.
The zero-pulse family alone is not proposed as universal. The one-pulse
family permits an initial upward change before the compensating tail.

One whole-source input is

    sum_(e_i=1) W_i=0 mod G, sum_(e_i=2) W_i=0 mod G.

Indeed N=sum W_i and D=sum(2^e_i-3)W_i; addition and subtraction,
with two a unit modulo G, give both relations. These are constraints of
one complete word, not independent residues. But the legal profile
H_i=1[e_i=2] merely rotates: f_i=e_(i+1). Its complement is illegal
at a 12 transition. The missing step must turn these relations into a
legal negative-charge selector with a nonbinary target. Unrestricted
integer combinations discard the literal and weight requirements.

No uniform selector theorem or implication to the nonbinary supplier is
claimed. A constructive replacement of the two profile families remains
possible if their ordinary coverage fails.

## Rational obstruction and source-conditioned repair

[[theory/g0_cycles/L9048_rational_pulse_supplier/_index|The rational full-gcd selector is false]] at every rotation
of 112111121212222222222. This does not refute ordinary L9040. The
[complete-block construction](block_suppliers.md) repairs that exact source,
and [[theory/g0_cycles/L9045_complete_source_run_quotients/_index|complete-source quotient bounds]] exclude it from the
[[theory/g0_cycles/L9049_size_conditioned_pulse_supplier/_index|open size-conditioned pulse proposal]]. The bounds do not
exclude the large deletion witness, whose full-identity repair is already
known and which also has a strict exact-gcd zero-pulse target: change
its third and fourth exponents22 to13. The [source quotient account](source_quotients.md)
records the complete source and the replay. The finite residue or weight computations here do not prove either
ordinary supplier.
