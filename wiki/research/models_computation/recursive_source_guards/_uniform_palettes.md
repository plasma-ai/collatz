---
name: research/models_computation/recursive_source_guards/_uniform_palettes
desc: "An exact obstruction for one uniform palette, and a variable companion prelude that escapes its completeness premise."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T18:48:45Z
---

# research/models_computation/recursive_source_guards/_uniform_palettes

***

Retain the [earlier-phase original equation](_preterminal_phase.md), the
same original n, R=rho(n), and its unchanged atom. At the h=3,e=2
interface the source is9u+2, where u+1=2^H*v and v3(v)=1. Write
H=3r+s, 0<=s<=2, v=3v' and Z=3^(2r+3)*v'. The source word
(OEO)^r reaches2^s*Z-7 at clock64+3r.

## What the constant-minus-one palette does not cover

For P_c=3^c*Z-1 and E=2r+3+c>=1, the positive odd predecessor
m_c=2*3^(E-1)*v'-1 has rank2^E*v' and reaches P_c in one step.
Eligibility must use the exact original R. Thus this palette provides
many possible low-rank labels, despite its large terminal values.

[[theory/models_computation/source_elimination/L5502_uniform_palette_exception/_index|The formal-constant obstruction]]
exhibits a dimension-1/3 set of source parity paths that none of these
affine identities can cover, even with every integer c and every clock.
Its source words have one of three fixed prefixes followed by arbitrary
OEO/OOE blocks. Their formal constant stays below -1, whereas every
word from a constant-minus-one companion stays at least -1.

This is an infinite algebraic obstruction, not an extrapolation of
finite survivor counts. Finite counts alone prove neither an asymptotic
dimension nor that eventual coverage fails. Even the proved adic set
does not supply a positive original in its infinite intersection.

Every finite odd Z cylinder is compatible with actual originals at a
fixed r,s. Indeed the original equation becomes

    3^7*X0+3^40*j=2^(H+9)*v'+295,
    X0=2845774708859980.

This specifies a unit v' class modulo3^40, while an odd Z cylinder
specifies an odd v' class modulo a power of two. The Chinese remainder
theorem gives infinitely many positive lifts. These are varying originals;
their binary branching counts are not original-source mass estimates.

## Variable native companion prefixes escape the completeness premise

A fixed affine label alpha*Z+beta with beta+1 nonzero has no automatic
large ternary rank saving. That observation does not classify companions
whose native prelude grows with r. For B=5 or7, take the original label

    m_(B,d,c)=2^(3r+d)*3^c*v'-B,       d,c>=0.

Its native (OOE)^r prefix for B=5, or (OEO)^r prefix for B=7,
reaches

    2^d*3^(c-3)*Z-B.

The selected original label has a scale of2^(3r)*v', while its displayed
terminal state has a scale of3^(2r)*v'. For each fixed d,c satisfying
2^d*3^c < 2^(s+64)/3^39, its value, and hence its rank, is below R
for all sufficiently large r, with the finite boundary checked against
the exact original equation. Thus constants other than -1 can occur
in a uniform terminal palette with eligible original labels.

[[theory/models_computation/source_elimination/L5503_companion_cycle_prelude/_index|A complete first family]]
uses B=5,d=0,c=1: m=u-4. For s=0,r>=24 and Z=71 modulo128,
the source suffix E^6 and companion suffix EOEEEO merge before any
source rank payment. The original clocks are70+H and H+6. The
companion prelude, its original rank and its signed occupation all
belong to the certificate; dropping that prelude is the mistaken
ineligibility inference.

The paired state is source=9*companion+38 at the start of these
simultaneous block words. Companion OOE and source OEO preserve that
relation and lower the common binary phase length by three. The exit
is (9*2^s*V-7,2^s*V-5), with V=3^(2r)*v odd. This is a complete
phase compression for that selected label, not a complete outward
selector. The next task is its exact complementary exit rule, retaining
the original m and R. A source value decrease, a literal eligible merger,
or a proved rule across successive exits is required; another list of
terminal residues alone does not resolve the target.

The first exits have a complete symbolic description. For s=1, source
OO and companion OE send the pair to (27P+80,P). For s=2, source
OEE and companion OOO send it to (P+12,P), with P the actual new
companion position. For s=0 put 2^s*V-5=2^e*P with P odd. If
b_e=T^e(38) and q_e counts the odd letters in that positive center's
first e steps, source and companion advance e letters to

    (9*3^q_e*P+b_e,P).

Indeed source9*2^e*P+38 has the center's native parities until those e
binary factors have been consumed. The center path is

    38,19,29,44,22,11,17,26,13,20,10,5,8,4,2,1,2,1,...

It has q_15=6. Thus b_e has two eventual modes but q_e is unbounded.
These formulas retain the eligible original m and its accumulated clock.
They supply neither persistent domination nor a uniform bound on the
source rank. Closing their actual onward exits is the remaining step
for this selected companion.

The [negative-prelude construction](_negative_preludes.md) supplies an
actual unpaid original exceeding the entire forward maximum of m=u-4,
so changing only that label's clock cannot protect every checkpoint.
It also shows that a negative-cycle palette can supply protected advancing
clocks on a tail where its affine-identity search has found no merger.
L5504 gives a general rational-center supplier; its finite comparison
horizon and the original-source exhaustion gap remain explicit.

## What a decreasing-parameter argument still owes

For a negative rational center kappa=-a/b with b positive odd,
Z=kappa modulo2^k implies that (bZ+a)/2^k is an integer. It does
not in general make (Z-kappa)/2^k an integer. For instance,
kappa=-1/3, Z=1, k=2 gives the latter value1/3.

Even for an integral center, saying that the next state is affine in a
smaller local coordinate does not prove descent through re-entry.
At kappa=-1, k=1, odd Z gives d=(Z+1)/2. The one-state affine
re-entry Z'=2d+1 has d'=d+1. Every state is in the same required
cylinder, but the putative rank increases. A valid argument needs an
actual cross-state inequality, with cleared denominators, all finite
exceptions, and the same original label. Finite state types or isolated
exceptional centers alone do not supply it.

The obstruction's two-block tail also has a concrete integer form.
If x is an odd positive source at a block boundary, put z=(x+5)/2.
Continued OOE or OEO blocks are exactly

    z=0 mod8: z'=9z/8,
    z=7 mod8: z'=(9z+1)/8.

Both increase positive z. Eliminating all such positive infinite tails
would require an arithmetic escape theorem for this two-digit recurrence;
none is proved here. Periodic block words give negative rational fixed
points because x maps to a*x+b with a>1 and b>0. That excludes their
positive periodic realizations, not arbitrary nonperiodic integer tails.

## Standing in the whole argument

The induction consumer and finite-stage summability remain available.
L5502 proves an obstruction at its restricted palette scope; L5503 proves
a new guarded supplier outside the alleged palette completeness. Neither
settles all exits or the absence of one fixed unresolved positive original.
The whole-target conclusion remains conditional. Native original guards
and positive control-cycle mass are retained in L5503's proof and evidence.
