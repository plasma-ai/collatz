---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/fractional_selection
desc: Signed fractional carries, original-rank debt, and the unsupplied fixed-integer selector.
tags: []
sources: []
created: '2026-10-26T20:00:00Z'
updated: 2026-10-26T22:13:59Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/fractional_selection

***

The hard link is a selector for one unchanged positive integer, not the
existence of more successful residue families. The full target sketch and
finite-stage consumer are on the [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination page]].

## Literal fractional coordinates

For a packet n=3^d u, ell>=3,d>=1,gcd(u,6)=1, write
n+5=2^(3ell+1)C, U=9^ell C=31 mod32, t=3ell+2,q=2ell+1,
and Y=(3U-7)/2. After k=d+q+e inverse odd letters and total clock
t+h, the actual value is

    m=(2^h u+b)/3^e.

The transitions are E:(h,e,b)->(h+1,e,2b) and
O:(h,e,b)->(h+1,e+1,2b-3^e). An O is legal only at the CURRENT
positive integer m=2 mod3. At the first fractional crossing, 3 does not
divide b, and this persists. A rational shadow is not a positive source.

For odd m put F=2^h u+b+3^e and s=v3(F)-e=v3(m+1). Then

    rho(pi(m))=2^s F/3^(e+s),
    [9*2^(h+s)-8*3^(d+e+s)]u
        <=8*3^(e+s)-9*2^s(b+3^e)

is precisely the required 8/9 contraction against the original n+1.
Canonicalization adds s odd letters before the common burst endpoint.
Spending a long O tail inside one fiber is not additional rank credit.
The literal calibration 2695 ->853 ->20 and 7 ->20 verifies a fractional
crossing, but is not a smaller-source success for 7.

## Constructors, complement and transfer

[[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_index|L5255 gives two incoming heads attached to the integral trunk]].
Their excess odd counts grow with d, while their quotient cochain costs
are d+2 and d+1. The unit-2 terminal obstruction is repaired by leaving
the trunk one step earlier. Their compatible CRT progressions can act
before any prescribed finite old forward window pays the original.

[[theory/models_computation/source_elimination/L5256_fractional_head_complement/_index|L5256 gives an exact complement of both head guards]].
Taking its actual first unforced endpoint retains the following state:

    H=v2(U+1), w=(U+1)/2^H, r=floor((H-2)/3),
    e=H-1-3r in {1,2,3}, A=3^(2r+1)w, c=(8/9)^ell,
    Z=2^e A-5, R=n+1=4c*2^(3r+e)w-2c-4.

The original ternary condition is preserved as

    w=(2^(3ell+1)+5*9^ell+3^(2ell+d)u0)
       *2^(-(3ell+H+1)) mod3^(2ell+d+2).

The inherited rank debt is
Z+1=(3/4)(9/8)^(ell+r)(R+2c+4)-4. Although v3(Z)=0,
[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 excludes a smaller ancestor through 2r+1 inverse odd letters at every clock]].
The theorem concerns the actual root Z; e=2 and e=3 can have other fiber
roots. The complete finite tests separately include all those roots.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_transfer|first-unforced branch formulas]]
retain the full debt for each of e=1,2,3. In the e=1,k=1 branch the next
free unit is w'=(3^(2r+1)w+1)/2^h, h=v2(3^(2r+1)w+1).
[[theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent/_index|L5259 proves that r can stay fixed while w and debt increase]].
Its repaired fuel v2((3^(2r+1)-2^(3r+2))w+1) decreases on fixed-r
repetitions, so one positive integer cannot repeat that branch forever.
The fuel can recharge arbitrarily at a switch of r; no fixed potential
alpha logw+beta r+gamma fuel with alpha>0 decreases on every transition.
This refutes that proposed repair, not every possible arithmetic ranking.

[[theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_index|L5260 constructs a direct head beyond the renewed reserve]].
It preserves the original complement residue and gives rank below
21R/64 with Q correction cost at most ell+r+2. Its first exact witness
is specified by a=42349,S=84716 and a short residue recipe; the full
original is reconstructed with exact integers. The large valuation in that
construction is an additional guard, not a property of every fixed w.

## Exact failure point and next test

[[theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions/_index|L5257 excludes the specified one- and two-head repairs at the retained meetings]].
The [[theory/models_computation/source_elimination/L5262_paired_packet_reset/_index|L5262 paired-packet reset]]
pays the long unchanged complement at a later meeting, before its first
later odd forward payment. The
[[theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head/_index|L5263 primitive fractional head]]
pays 1203195 at original clock4 with 33 incoming excess odd steps and
quotient cost13. Both have full symbolic guards and original-rank bounds.
The [[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|L5261 all-clock criterion]]
excludes the narrower odd minus-one and exact negative fractional h-cut
grammars for that same source. Even cuts and positive clock excess retain
their separate scopes.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection|primitive selector analysis]]
records the dyadic transfer, bounded negative-root spectra and complete
finite incoming census. A primitive first intersection prevents terminal
cycle padding from masquerading as early coverage. The finite census is
an instance finder, not a forcing theorem for entry into smaller orbits.

The post-mortem retains actual fractional words with original arithmetic
and rank debt. The exact remaining link is a same-source transition on
the guard complement that forces payment, followed by a general-source
bridge outside the packet domain. Neither has been proved. Successful
progressions and a larger finite census do not supply source extinction.
That global condition remains equivalent to Collatz; no referee has
confirmed a strict weakening. Native control cycles preserve positive
mass, and the successful OO prefix fails their parity guards. CRT families
and their inverse limits cannot replace the positive integer being followed.
