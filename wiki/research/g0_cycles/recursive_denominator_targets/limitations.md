---
name: research/g0_cycles/recursive_denominator_targets/limitations
desc: "Exact failed inferences, rational counterexamples and the scope of recursive repairs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:21:05Z
---

# research/g0_cycles/recursive_denominator_targets/limitations

***

The following failures retain their exact quantifiers. None is a
counterexample to an ordinary positive cycle statement.

**Exact gcd from smooth coefficients.** L9033's exchange gains eleven
on its displayed witness. L9036's long-run map gains seven on the
primitive source with two-run lengths (3,3,2,2,2,2,2,2,2,2,2,2,2,2,14),
K=74,A=118,N=1727779073745103539472617355282678945,
D=129551403041776398519390434197132375,g=5. The reduced
D/g is divisible by 35. The alternative (135x+335)/64 gains five,
so that two-map repair also fails equality. Ordinary descent survives:
then the entire D is already in g. Exact equality needs a source-specific
guard or another target, not only a denominator supported on two and three.

**Full-divisor CRT without size.** For w=1^r v set M=2^sum(v)3^length(v).
The full D is a unit modulo M. If 0<Phi(v)<M and rho is the least
nonnegative residue Phi(v)D^(-1) modulo M, then
rho D=Phi(v)+qM with q>=0. Here q=0 is precisely D|Phi(v).
The identity is exact; proving q>=1 would already exclude the ordinary
source. It supplies no independent positive size bound.

**Deletion cores need not lie below D.** The exact primitive source in
evidence/assets/bounded_word.json has 265 double-one runs, with 217
three-runs and 48 two-runs. It has K=1277,A=2024,g=1 and minimum
greater than 127955. At every two-run boundary,
(x_after-1)/(2*3^n)>2369. Thus no such deletion core lies below D,
even far above the ordinary minimum threshold. This refutes that rational
size repair. L9036 nevertheless produces a target with 482 blocks instead
of 747. Beyond four runs, sharper exclusion needs extra complete-source
information or a different target construction.

**A complete mixed-run scalar obstruction.** The source with run lengths
(1,2,3,3,4,3,4) has K=34,A=54,N=86070024323609185,
D=1337216809815415,g=5 and minimum
17214004864721837/267443361963083>33. At every rotation, the
maps (21x+29)/16, (97x+41)/48, (37x+5)/24, (31x-61)/12
and (49x-19)/60 give no literal target carrying g with smaller rank.
The first four have no literal target in the cell; the last has seven
but loses five each time. This is a dictionary obstruction only:
t=1^33 21 has N_t=16677164519797385, exact gcd five and rank (20,1).
The [signed-tail repair](signed_tails.md) has rank (20,19). The source
is rational, since g!=D; separate minimum bounds do not repair the dictionary.

**The unrestricted nonbinary rational supplier is false.** For
w=(3,2,1,1,1,1,4,1,1), K=9,A=15,N=125785,D=13085,g=5,
rank=(6,3), no same-total target with smaller primitive rank has numerator
divisible by five. The checker exhausts all 195 potentially smaller-rank
targets, including repeated roots. The ordinary-only supplier remains open.
For P=(N+D)/2,Q=(N-D)/2, extending a word of sum a by c gives

    P'=3P+(2^(c-1)-1)2^a,
    Q'=3Q+(2-2^(c-1))2^a.

The favorable Q-increment is binary-specific. The ordinary open step
141->53 has exponent three and Q(3)=-2. Large integer prefixes cannot
replace complete closed-source admission and size.

**Formal ideals and fixed grammars.** L9035 blocks a uniform-X identity
on 11222, while L9036 supplies a numeric target at X=2. Passing
first-order prime tests does not certify higher prime-power membership.
A common coefficient map on separate short generators can fail even
though complete-prefix regrouping succeeds, as L9038 demonstrates.
Finite companion-map and insertion-grammar failures only limit their
tested domains, never arbitrary complete-source recursion.

A repair commuting with the one-step affine map F_1 requires
H(x)+1=lambda(x+1). If it also admits a same-total target for 1^r2,
that target has one two and is a rotation, forcing
lambda=(3/2)^j, 0<=j<=r. On every 1^r2^n this is then the same
forward rotation and saves no blocks. This particular repair is non-strict;
source-conditioned coefficients or intermediate division changes are outside it.

The full-G signed tail is an unrefuted replacement with successful first
tests. Uniform existence on an ordinary source and the nonbinary ordinary
supplier remain open; finite method failures decide neither.

**C-anchor restrictions and complete-source repairs.** Compatible entry,
exit and one-return word equations do coexist in multiplier61. Their
two-insertion core requires j>=2; this does not decide the all-j landing
question. A multiplier73 binary normalizer need not land in another
fixed grammar, but its actual-minimum reduction proves strict ordinary
rank descent directly. The
[[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/_index|cyclic-anchor account]]
retains these exact failures, the restricted three-context enumeration,
and complete fixed-anchor decisions. The clustered 141-letter source
defeats every tested transported anchor, yet its entire fixed-defect
family is nonordinary by a full-divisor identity. A failure of those
rational representations is therefore not an ordinary hard instance.
