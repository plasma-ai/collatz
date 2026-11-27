---
name: theory/g0_cycles/L2288_deep_minimum_window_shadow/_proof
desc: "A primitive far-cell rational cycle has an ordinary minimum-window witness beyond two specified logarithmic depths."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:35:00Z
---

# theory/g0_cycles/L2288_deep_minimum_window_shadow/_proof

***

Use the exact exponent lists

```
f=(1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,1,
   2,1,1,1,1,1,3,1,1,1)
p=(2,5,2,5,2,5,2,4,2,3,3,2,5,2,3,3,2,2,3,2,2,2,3,2)
w=f 1^8624 (5023) p.
```

For any word v, write T_v(x)=(3^|v|*x+C(v))/2^E(v). The carry can be
computed from C=E=0 by C<-3C+2^E and E<-E+a for each successive letter a.
For w take D=2^13756-3^8679 and x_0=C(w)/D. This is the unique rational
fixed point. The exact check gives

\[
 309D<10C(w)<310D,
 \quad13756\cdot7867-8679\cdot12469=1,
 \quad3^{7867}<2^{12469}.
\]

The checker iterates every numerator with denominator D, requiring exact
division and an odd quotient at each letter. It checks positivity, closure
and that the initial value is the unique minimum. The uniquely occurring
letter 5023 prevents any proper period of the exponent word, so the cycle
is primitive. The initial value is approximately 30.9676408334; this display
is not used in the proof.

Starting from the ordinary integer 31, the inverse rows for p give an
ordinary path beginning at 31825391857 and ending
... -> 257 -> 193 -> 145 -> 109 -> 41 -> 31.
The outgoing f-path is the first 30 actual odd steps of 31, ending at
3077. Every integer is at least 31. For each incoming and outgoing row,
compare its integer state y and rational numerator N/D to the same
half-open interval [2^j,2^(j+1)); all comparisons pass exactly.

The source congruences are

\[
 2^{E(p)}x\equiv C(p)\pmod {3^{24}},\qquad
 3^{30}x+C(f)\equiv2^{E(f)}\pmod {2^{E(f)+1}}.
\]

They are independent moduli and both hold for x=31. Their combined
modulus is 2^(E(f)+1)*3^24=1242138237552981939585024, hence the mixed
class is exactly the one stated. The check additionally verifies
3^17<=2*8679^2<3^18 and ceil(log_2 8679)=14.

At the first unretained future step, 3*3077+1=9232=16*577. Its literal
exponent is 4, whereas w requests 1. Thus the actual integer path does
not close on this rational word. The proof uses one actual ordinary
context, not independent congruence edges, and states precisely where
that context stops supplying the rational cycle's future.
