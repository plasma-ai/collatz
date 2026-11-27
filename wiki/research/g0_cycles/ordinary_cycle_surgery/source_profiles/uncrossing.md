---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/uncrossing
desc: "Rotation lattices preserve legality but not individual divisibility; an exact two-level reflection supplies a conditional minimum descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/uncrossing

***

Extend B_(i+K)=B_i+A. Each source rotation supplies the anchored profile

    H^r_i=B_(i+r)-B_r-B_i, H^r_0=0.

Its word is e rotated by r and its full numerator is divisible by G.
Legal profiles satisfy H_i<=H_(i+1)+e_i-1. Taking coordinatewise min
or max preserves these inequalities, hence produces legal same-count
words. Any coordinatewise order statistic of finitely many legal profiles
is legal as well.

Writing S(H)=sum W_i2^H_i, one has

    S(min(H,J))+S(max(H,J))=S(H)+S(J).

This preserves a sum of residues, not each target residue. If
I={i:H_i>J_i}, the exact missing congruence is

    G | Q_I, Q_I=sum_(i in I)W_i(2^H_i-2^J_i).

For source rotations the actual integer rows express this as endpoint
flux. Set Z_i=2^H_i x_(i+r)-2^J_i x_(i+s), with constant shifts
included in H,J. Their lifted recurrences give

    c(2^H_i-2^J_i)=2^e_i Z_(i+1)-g Z_i.

Extend W_K=2^A/g if the endpoint is K. Thus on a nonwrapping interval [a,b] its charge is
(g/c)(W_(b+1)Z_(b+1)-W_a Z_a). Integer endpoints do not force the
whole source divisor into that boundary expression.

There is an actual integer countercontrol to an unconditional uncrossing
law. For 5x+1, source e=(1,3,3), states (17,43,27), Delta=G=3,
W=(25,10,16), the admitted profiles

    H=(1,1,1), S(H)=102;
    J=(0,2,2), S(J)=129

have meet (0,1,1) and join (1,2,2), weighted sums 77 and 154.
Both target words are (2,3,2), with numerator 77, hence nonintegral.
The sum 231 is divisible by three. A 3x-1 control through 17 also
fails separate admission, with the exact targets retained by the evidence.

There is a separate whole-family direction obstruction. If every raw
H^r_i>=0, any expression generated from the rotations by finitely many
min/max operations and constant integer shifts satisfies H_i>=H_0.
Consequently its target start is at least the source minimum. This holds
at every target cut, not just the displayed cut: target rotation is

    T_j(H)_i=H^j_i+H_(i+j)-H_j,
    H^j_i+H^r_(i+j)=H^(r+j)_i+H^r_j,

so the same lattice of expressions is closed under recutting.
The q59 minimum word (1,2,1,2,1,3) has this property. No member of
that entire lattice can lower its minimum, even if admitted. This is a
rational-source obstruction to this family, not a counterexample to an
ordinary-only supplier.

The complete pair test covers every rotation pair and every relative
integer shift between its crossing extrema; shifts beyond those extrema
give only the input words. On S2 it gives 8,932 distinct target words,
40 smaller at the original cut, and none admitted and smaller. Recutting
all targets does not repair it. Sorting all 58 rotation profiles gives
five smaller ranks, but all 58 ranks have nonzero residue modulo G=2435041.
Clipping by constant profiles fails on the same source. The source rows
and their total zero sum have not supplied the individual crossing charge.

## Legal two-level reflection

Suppose a nonconstant rotation profile at the source minimum has two
levels {0,h}. Necessarily h>0: a negative second level would make that
source rotation smaller than the source minimum. Put

    t_i=2e_i-e_(i+r), V=sum_(H_i=h)W_i.

When every t_i>=1, the reflected profile is a legal target. Exactly,

    rho_rot=rho_e+(2^h-1)V,
    rho_t=((2^h+1)rho_e-rho_rot)/2^h < rho_e.

The whole G divides rho_t because it divides both original numerators
and is odd. On an ordinary source this is a complete smaller-minimum
ordinary constructor. It is extrapolation outside the rotation convex
hull; no interior interpolation residual is silently dropped.

For q59, reflection of rotations 2 and 4 produces

    (1,2,1,1,1,4), value185/59,
    (1,1,1,2,1,4), value149/59,

below the source minimum217/59, with full G=5. This repairs the
whole-lattice direction failure on that fixture.

It cannot act nontrivially on a binary source e_i in {1,2}. A distinct
rotation has some e_i=1 and e_(i+r)=2, so t_i=0. The binary residual
therefore needs a legalizing operation, not a claim that reflection
already gives a literal Collatz cycle. No ordinary-source existence of
an eligible reflection has been proved.

The source and every required target are reconstructed by the linked
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/_index|finite
evidence]]. These are author arguments and exact scoped obstructions.
The original minimum objective is essential: the q59 reflections retain
primitive period and increase maximum, so they do not lower an unrelated
period/maximum rank. A binary legalizing operation is developed in
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/donors|the donor face]].
