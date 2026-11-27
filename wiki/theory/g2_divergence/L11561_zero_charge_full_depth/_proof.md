---
name: theory/g2_divergence/L11561_zero_charge_full_depth/_proof
title: "Zero relative charge with large same-source complete depth"
desc: "Complete author argument with ordinary guards and original-source scope."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:00:00Z
---

# Zero relative charge with large same-source complete depth

***

For the positive shortcut map T(x)=(3x+1)/2 on odd x and x/2 on
even x, put d(x)=v2(x+1), J9(x)=(x+1)^9/2^(8d(x)), and
D(x)=sup_(h>=0)(3d(T^h x)-2h). A source is paid when its ORIGINAL J9 is smaller.
All clocks and gains in this argument start at the stated positive integers.
S denotes the divergent positive ordinary starts with cofinally bounded D.
Author-recorded proof; no independent verification or whole-target conclusion.

Prescribe a deep source at a G cut by

    Y=2^R u, u odd,
    X=(36Y+76)/17.

For an original A^k input let Pk=243^k,Qk=128^k and
ck=136(Pk-Qk)/115. Define

    N=(Qk X-ck)/Pk,
    M=(459N-312)/1024.

The original binary and ternary guards are imposed together: solve the exact
linear congruence for u modulo17*3^(5k-2), then retain an odd positive lift.
Both n=N-1 and m=M-1 are integral, positive and J9(m)<J9(n). Actual forward
iteration verifies the original A^k prefix and the source cut at s=7k-8.
There is no rational source replacing m and no price charged at the later cut.

For k=2, the tests R=8,16,32,64,128,256,512 produce ordinary n with full
D(n)=9. For R>=16 the corresponding full D(m) is3R-12, up to1524. Some
also satisfy the entire odd-ancestor floor through input clock14. Hence an
initial G membership, payment and good input D do not imply the finite-atlas
depth bound once continuation leaves the atlas. These are finite examples;
there is no assertion of an infinite ordinary family with all these D values.

## Four retained late witnesses

The strongest direct floor repair was tested, rather than stopped at the
early counterexamples. Set R=7k after an original A^k prefix, using the SAME
source M above. Positive three-divisible pd witnesses pass both complete
finite floors at EVERY input clock, including the entire R-step shadow:

| k | source cut s | source depth R | floor through input clock | full D(n) | full D(m) | D at input cut | D at source cut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 48 | 56 | 112 | 9 | 72 | 6 | 168 |
| 16 | 104 | 112 | 224 | 9 | 128 | 6 | 336 |
| 32 | 216 | 224 | 448 | 9 | 240 | 6 | 672 |
| 64 | 440 | 448 | 896 | 9 | 464 | 6 | 1344 |

Here "both floors" means J9(T^t n)>=J9(n) and
J9(A(T^t n))>=J9(n), A(x)=2^v(x+1)/3^v-1,v=v3(x+1), through the listed
clock. The k=4 search found no fixture in its stated200 lifts; it is not an
impossibility assertion. Full D in the table is the entire-future quantity,
computed with the held universal15*bit_length cutoff, not a truncated peak.

The k=8 retained witness is

    n=39607969188050873742730689573846183,
    m=17753962751284522507727916517964255.

It has D(n)=9,D(m)=72, original d(n)=3,d(m)=5, and keeps both floors through
112. All larger exact integers and congruences are in the rerunnable JSON.
No one of these n is asserted to be a complete minimum in S.

The missing full-D information is particularly visible in the actual cost:
during each prescribed source odd run, the source has NO even deposits.
The identity H_next/H=[1+(1-j)/Y]/[1+(1-i)/X] gives H_next<=H throughout, so the positive relative-carry charge
on the WHOLE deep run is EXACTLY ZERO. For k=8, |rho| never exceeds

    1/69558952282179497292971985159802303.

Nevertheless the output cut has full D168. All gain changes are retained:
the source odd-count excess in these four runs is24,46,94,187; the slope
increases by3 to those powers, and the actual original ratio at the end is

    P_input/Q_source = (243/256)*3^(-excess).

The small signed relative carry therefore neither hides the variable slope
nor controls D. This is an exact finite failure of replacing the joint
source-depth requirement by positive carry credit plus these finite floors.
It does not refute a complete-minimum infinite supplier, and it does not
refute H2 merely because one finite D is large. It shows where that supplier
must use stronger information.

## Certification of the entire future supremum

For any positive shortcut orbit X_h=T^h(x)+1, X_h<=(3/2)^h(x+1).
The exact inequality243<256 implies log2(3/2)<3/5. If B is the bit length
of x+1, then 3d(T^h x)-2h<3B-h/5. For h>=15B this is negative, while
the supremum is at least0. Thus the finite check through15B is the ENTIRE
D, not a stopping-time or finite-window approximation. The evidence replays
the integers and computes both complete depths and every displayed floor.

The relative-charge identity here is specific to shifted positive ternary
steps. Signed and quinary odd steps have additive term-1 rather than0.
Their native cycles are replayed and are not excluded.


The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.
