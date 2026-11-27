---
name: theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head/_proof
desc: "A fixed 56-letter fractional head pays the original rank on an explicit ternary progression and has quotient cochain cost thirteen."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head/_proof

***

Author-recorded proof, with a finite exhaustive component.

## Guarded identity

Use the positive-core definitions of L5150: for odd x,
x+1=2^i*3^b*v, pi(x)=(i+b,v), rho(j,v)=2^j*v and
Q(j,v)=pi(oddpart(3^j*v-1)). For even x use its odd part in pi.
Let B=3l+1, D=3^33, N=31225341618187427 and

    W=OOOOOEOOEEOOEOOOOOEOOOOEOEOOEOOEOEEOOOOOEEOOOOEEEEEOOOEE.

The word has length 56 and 36 odd letters. For n=2^B*C-5 one has
n=11 mod16, so the word OOEO is legal and ends at

    (27n+23)/16=27*2^(B-4)*C-7.

Reverse W with E:z->2z and O:z->(2z-1)/3. Its coefficient multiplier is
2^56/3^36, and its shadow sends -7 exactly to -N/D. The latter is a
finite rational identity specified completely by W and the recurrence;
the evidence recomputes it. Therefore the terminal affine value is

    p=(2^(B+52)*C-N)/D.

The stated congruence makes it integral. The
[[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|final-integrality lemma of L5261]]
then proves every intermediate inverse parity and positivity guard. Also
2^(B+52)*C>N already at B=4,C=1, and its numerator is odd, so p is
positive odd. Reducing the congruence modulo three gives 2^B*C=2 mod3,
hence 3|n. This proves the actual clocks 4/56 for every stated parameter.

## Uniform rank bound

For any odd p, rho(pi(p))=(2/3)^v3(p+1)*(p+1)<=p+1. Rewrite
p=[2^52*(n+5)-N]/D and note the positive exact constants

    8D-9*2^52=3940087886109720,
    9N-45*2^52-D=72807030765459000.

Consequently

    8D*(n+1)-9D*(p+1)
      =(8D-9*2^52)*n+(9N-45*2^52-D)>0.

This proves strict 8/9 payment against the original R=n+1.

For l>=2, the original ranks at clocks 0,1 are R; at clocks 2,3,4,
taking odd part for even values, they equal (9/8)*2^B*C-4>R.
To see this directly, the five values begin

    n,
    3*2^(B-1)*C-7,
    9*2^(B-2)*C-10,
    9*2^(B-3)*C-5,
    27*2^(B-4)*C-7.

Their x+1 valuations give the stated ranks. The first OOE completes one
quotient burst, and the final O stays in that next fiber. W has twelve
complete odd/even blocks and ends at the same odd value. Hence
Q(pi(n))=Q^12(pi(p)). The
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|unequal-clock identity of L5250]]
gives

    (I-L)h=delta_pi(n)-delta_pi(p),
    h=delta_pi(n)-sum_(i=0..11)L^i delta_pi(p), norm_1(h)<=13.

For l=1 the literal identity and rank bound still hold; neither this
quotient-clock assertion nor absence of early rank payment is asserted.

## Same-source and primitive qualifications

Because 2 is invertible modulo D, every l has one congruence class of C
modulo D, with infinitely many positive odd members. At l=3 it contains
C=1175+2D*j, j>=0, yielding

    n=1203195+2^11*D*j, p=974751+2^63*j.

At j=0 the merger is at 2030393. Its clock/count charge is
(e,a)=(62,-33), and beta=-N/D. Common forward continuation preserves
these quantities. The witness first meets at original clock 4, before
the first later odd rank decrease at clock 26. It uses no repeated
terminal cycle or assumption that the original reaches 1.

## Complete finite census and its scope

Every quotient state of rank <1203196 has the unique canonical odd
representative p=rho-1 with 1<=p<1203195 and p=1 or 3 mod6. There are
401065 such starts. Every other odd representative of its fiber lies on
its initial O run, so their future values are covered by the canonical
start's complete orbit.

The evidence resolves all these starts to the explicit 1,2 cycle,
memoizing tails only after they have resolved. An unresolved repeated
state or exhausted safety bound fails the computation. The complete
resolved union has 1683648 states; at most 183 new states precede an
already resolved tail. None of the literal original states at clocks
0..3 lies in that union. The clock-4 state 2030393 does.

A second complete memoized pass computes first-hit clock and odd count
at 2030393, with 1,2 classified as nonhits. Exactly these canonical
starts hit it:

| p | First-hit clock | Odd count |
| --- | ---: | ---: |
| 900511 | 86 | 55 |
| 974751 | 56 | 36 |
| 1200681 | 88 | 56 |

The three paths are replayed literally. Thus 974751 minimizes both
quantities among canonical starts at this target. Noncanonical fiber
representatives can omit initial O steps; no minimum over those is
asserted. The original clock-3 and clock-4 values share a quotient fiber,
so absence of the literal clock-3 value does not exclude that quotient
state. The census is an exact finite instance result, not a forcing
principle for entry into the union of smaller orbits.

## Controls and standing

Every original is 3 mod8. The native 3x-1 and 5x+1 odd steps both send
it to an even value, so the second O of OOEO is illegal there. This
certificate does not prove termination for those control maps. Its
integrality guard is on the same positive C; changing a CRT representative
is not allowed when testing a prescribed source.

The uniform identities are author proofs; the finite census is executable
author evidence. No independent review, target proof or universal selector
is claimed. The subsequent source-extinction gap remains open.
