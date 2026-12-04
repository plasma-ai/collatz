---
name: theory/models_computation/L9724_pumped_terminal_fibres/_proof
title: "Proof of the pumped terminal fibres"
desc: "Literal native words, a modular exponent progression and an exact affine loop prove the finite-source family and its conditional future exclusion."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-12-04T04:12:38Z
---

# Proof of the pumped terminal fibres

***

The complete proof is sections 1 to 4 below. Section 3 gives the
additional arbitrary finite A/B past. Its target endpoint c is defined in
[[theory/models_computation/L9725_terminal_congruence_density/_proof|the proof of L9725]].
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/construction|The fixed-entry construction]] keeps the tests and the remaining scope.
The next two paragraphs name the proof's clauses.

The base ray has target absorption at 96 and source escape at 134.
The identity G(H(z))=H(F_R(z)) with H(z)=16z+27 adds (75,119)
to both paths at each repetition. Compatibility of the logarithms at
powers of three and at 13 gives infinitely many ordinary inputs for
every repetition count; endpoint integrality recovers every intermediate
native phase. All target productions are compared with an actual
source production at each entrance.

At the production zero the forbidden source prefix has even count 211.
The normalized-to-original coordinate adds seven dyadic bits, giving
v2(z-z_*)<=204 for an actual continuing P/Q source. Subtracting the
production denominator exponent 201 gives the bound three. Pumping
adds 119k to both relevant exponents, so this bound is unchanged.
The three possible terminal endpoints fail ordinary integrality. This
last argument uses the entire future hypothesis; it does not exclude
the finite terminal families.

Use P=12122, Q=1212122, A=PPQ and B=PQ. At a cut after Q,

    x=(93312z+319)/13,
    R_m(z)=(3^(5m+7) z+2^(8m))/2^(8m+11),  m=1,2.

An actual ordinary input has z positive integral, z=10 modulo 13 and
2048z=1 modulo 2187. The fixed target entry is H(z)=16z+27.

## 1. A terminal ray from the actual fixed entry

Let

    C = 10305251218544443423987264768666024169135984827879991137571072,
    J0 = 10558554940167511177361423703513184023132794433079,
    L = 18553590746352407917312600671562365817275870792036.

For any j>=0 put J=J0+Lj, T=2^J and

    z=(T-C)/3^96,  y=16z+27.

The exact witness is the literal terminal witness `wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/evidence/assets/fixed_entry_terminal_witness.json`. Its 95 target
exponents have sum 205. Their affine composition gives the next unhalved
production

    (3^96 z+C)/2^201 = 2^(J-201).

Thus the next native exponent is J-201 and the target reaches one at
odd step 96. Its complete even count is J+4. The source's first 96 odd
steps have even count 152: the debt is J-148, and counts do not close.

Write m=13*3^103 and let r be the unique class modulo 13*2187 with
r=10 modulo 13 and 2048r=1 modulo 2187. Exact exponentiation checks

    2^J0 = C+3^96 r modulo m,   2^L = 1 modulo m.

These imply positive integral z, its actual residue at 13 and an integral
incoming Q. The original x and its incoming-Q preimage are positive odd
integers. For each required production uT+v before the variable target
step, v is nonzero with the specified valuation, and J+v2(u)>v2(v).
The literal words therefore give exact native exponents, not merely
affine identities. Positivity and every height inequality already hold
for all real T>=2^1000, well below the first parameter.

The complete target maximum is attained at its seventh production:

    M_target=2187z/8+484 < 3x+1=(279936z+970)/13.

The certificate checks all 96 unhalved productions, including the large
last one. Every later terminal production is four and satisfies the same
strict charge. The payer is one actual source production, so no maximum
phase normalization or omitted intermediate charge is used.

The source follows the complete macros BABABBABB and part of the next
macro. Its first P/Q failure is at odd step 134; the 134 exponents have
sum 211. In particular the source stays in the alphabet strictly beyond
the target's terminal absorption. This refutes the claim that reaching
one from a fixed allowed entry must occur after the source first escapes.
The hypothesis concerns a finite ordinary source segment; it does not
require source closure.

## 2. An exact loop makes the finite guard arbitrarily long

There is an affine return at H on the source word R=ABABA. Its source
and target words both have type (75,119). The target word is retained
literally in the literal loop witness `wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/terminal_fibres/evidence/assets/pump_witness.json`. Put

    N=3^75, B0=2^119,
    C_R=1566473289457100471068354429911040,
    F_R(z)=(Nz+C_R)/B0.

The complete target word G satisfies the polynomial identity

    G(H(z))=H(F_R(z)).

The one-loop certificate checks every target production against the
first actual source production (279936z+970)/13, strictly for z>=1000.
Also 0<N/B0<1 and F_R(1)<1. Hence inverse repetitions starting from
z>=1000 strictly increase z; every repetition has the same valid height
charge at its own source entrance.

The integrality step is essential. For a positive exponent word, if its
two endpoints are integers, all intermediate rational labels have only
power-of-two denominators from forward evaluation and only powers of
three from backward evaluation. They are therefore integers. If the last
endpoint is odd, backward evaluation makes every label odd and every
prescribed exponent native. In this construction positivity follows
from positive affine slopes and sufficiently large T. This argument is
used for actual endpoints, not for arbitrary rational loop anchors.

For k repetitions define t_k=96+75k and

    C_0=C,  C_(k+1)=B0 C_k+3^t_k C_R.

Choose an exponent J with

    2^J = C_k+3^t_k r modulo 13*3^(t_k+7),

and large enough that J-119k>=10000. Then

    z_start=(2^J-C_k)/3^t_k,
    F_R^k(z_start)=(2^(J-119k)-C)/3^96.

Such exponents exist for every k. Two is a primitive root modulo every
power of three, so the congruence there always has a unique logarithm
modulo 2*3^(t_k+6). Modulo 13 its order is 12. Compatibility is equality
of the logarithms modulo six. The maps preserve z=10 modulo 13:

    C_R=(B0-N)*10 modulo 13.

Consequently the required residue at 13 for k repetitions is multiplied
by B0^k relative to the base ray; modulo nine it is multiplied by the
same B0^k. Both logarithms shift by 119k, so the base compatibility
persists. The resulting progression has period 4*3^(t_k+6).

Ordinary integrality at the initial endpoint and at the terminal-ray
endpoint gives all native source and target loop phases by the preceding
denominator argument. Each loop gains exactly (75,119) in both paths.
The full family therefore has

    target terminal step: 75k+96;
    source first P/Q failure: 75k+134;
    target even count to terminal: J+4;
    source even count at that matched time: 119k+152.

Every target production is strictly below an actual source production.
Thus any prescribed finite initial source-window length can be exceeded
while retaining the fixed entry, ordinary integrality, the incoming Q,
all native exponents and full-height descent, followed by terminal
absorption. No restored-count cycle is produced. R is a recurring affine
row, but here it is traversed only finitely many times; its fixed point
has 0<z<1 and is not an ordinary source in this coordinate.

## 3. Arbitrary finite source past does not cure the failure

A prescribed finite A/B past imposes a congruence modulo 3^h on the
current normalized z. Its maps and inverse maps preserve the residue
10 at 13. At large positive parameters all past inputs are positive,
and endpoint integrality gives all native past phases. Thus finite past
information of arbitrary length can be imposed. This includes the actual
incoming Q and preserves a fixed chosen entry; the entry is fixed before any terminal input is constructed.

For the pumped family itself, this extra past can be imposed while keeping
c=1 and every height charge: refine the congruence at three to the needed
power. Since t_k>=2, changing that past residue does not change the
required residue of 2^J modulo nine or modulo 13. The compatibility
proved in section 2 therefore persists. The parameter can always be
chosen large enough to make the whole finite past positive.

## 4. The full future assumption rejects these rays exactly

For the base ray the zero z_*=-C/3^96 has a forbidden source prefix
ending at odd step 134, with even sum 211. The original-coordinate
difference has valuation v2(z-z_*)+7. Thus v2(z-z_*)>=205 would
force the actual source to share the forbidden prefix. Any source that
really continues indefinitely in P/Q must satisfy

    v2(z-z_*)<=204.

The target production at step 96 is
3^96(z-z_*)/2^201, so its native exponent is at most three.
For the k-loop family the source even sum gains 119k and the target
coefficient loses the same 119k powers of two. The upper bound remains
three for every k.

Moreover a terminal endpoint at that step with exponent e=1,2,3
would require an integral base endpoint

    (2^(201+e)-C)/3^96.

The virtual base endpoint obtained by applying F_R^k has a power-of-two
denominator from an integral initial z. The displayed expression has
a power-of-three denominator. It must therefore be integral. None of
the three values is integral, by exact modular remainders. Hence the
whole-source guard rules out terminal absorption at this decisive step
for the entire pumped family. This is a successful restricted repair;
it is not a proof that every later reachable terminal ray has a finite
source escape, or that every intervening target production stays below
the global maximum.
