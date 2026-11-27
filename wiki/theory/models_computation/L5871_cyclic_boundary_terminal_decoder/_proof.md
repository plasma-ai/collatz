---
name: theory/models_computation/L5871_cyclic_boundary_terminal_decoder/_proof
title: "Proof of L5871"
desc: "Modulo 21 corrections at length-two or length-three source blocks force any terminal image to have a terminal source."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of L5871

***

Use \(F_U(x)=(3^b x+B(U))/2^a\) for a source block \(U\) of length \(a\)
with \(b\) ones. If adjacent target boundaries are \(r,s\in\{1,2\}\),
the source equation and the two boundary congruences imply

\[
 \Delta(U;r,s)=2^as-3^br-B(U)\equiv0\pmod {21}.
\]

These are all possibilities for lengths 2 and 3:

| U | \(1,1\) | \(1,2\) | \(2,1\) | \(2,2\) |
| --- | ---: | ---: | ---: | ---: |
| 00 | 3 | 7 | 2 | 6 |
| 01 | -1 | 3 | -4 | 0 |
| 10 | 0 | 4 | -3 | 1 |
| 11 | -10 | -6 | -19 | -15 |
| 000 | 7 | 15 | 6 | 14 |
| 001 | 1 | 9 | -2 | 6 |
| 010 | 3 | 11 | 0 | 8 |
| 011 | -11 | -3 | -20 | -12 |
| 100 | 4 | 12 | 1 | 9 |
| 101 | -8 | 0 | -17 | -9 |
| 110 | -6 | 2 | -15 | -7 |
| 111 | -38 | -30 | -65 | -57 |

No nonzero entry is divisible by 21. The zeros are precisely the actual
terminal transitions \(10:1\to1\), \(01:2\to2\), \(101:1\to2\),
and \(010:2\to1\). Thus the source word is terminal and its unique
periodic point is 1 or 2. The evidence recomputes all entries and checks
that 21 is the smallest odd modulus greater than 1 with this property.

For the general bound, induction on length gives
\(0\le B(U)\le3^a-2^a\). Indeed append a zero and the bound increases;
append a one and use \(B(U1)=3B(U)+2^a\).
Therefore, for terminal \(r,s\),

\[
 |\Delta(U;r,s)|\le3^{a+1}-2^{a+1}
 \le3^{h+1}-2^{h+1}.
\]

The negative extreme uses the all-one word, \(r=2,s=1\). The positive
extreme is at most \(2^{a+1}-1\le3^{a+1}-2^{a+1}\) for \(a\ge1\).
Reduction modulo the stated \(M\) forces every defect to vanish.
The exact affine equations then carry the terminal boundary states
round the old word. Its unique fixed point is that initial 1 or 2;
its prescribed parity word is therefore terminal as well.

The proof also applies to rational source states integral at all primes
dividing the modulus, with boundary congruences in that localization.
This observation does not produce ordinary integer corrections.

**Controls and gap.** The coefficient 3, positive unit and terminal
alphabet \({1,2}\) determine the table. The negative-unit and quinary
native maps have different tables or terminal alphabets. The complete
2/3-to-1/2 calibration test yields no strict positive output with all
corrections in \(21\mathbb Z\). A selector landing in this class remains
unproved. The theorem constrains complete cyclic boundaries; it is not
a finite Boolean map preserving all positive integers.
