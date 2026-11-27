---
name: theory/g0_cycles/L8650_native_transfer_interpolation/_refutation
desc: "Exact native endpoint and all-path potential certificate refuting transfer interpolation."
tags: []
sources: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8650_native_transfer_interpolation/_refutation

***

## Actual native endpoints

Take a=0012, b=2100 in paired labels and (k,E)=(11,19). Let

$$X=1165825,\qquad Y=2118727.$$

Both are 1 mod 18. Their positive ordinary predecessors through 22
are (16X-7)/9 and (16Y-7)/9. Following the actual native exponent
words gives outputs 393913 and 715879 respectively. Thus endpoint
order holds. The counterexample is to interpolation, not return order.
The label sum is three; doubled counts also obey S=0 mod 6 and have
gcd(K,A)=2. No closed source realization is asserted.

## Complete finite potential

There are sixteen four-label words with sum three. They form the whole
cumulative-order interval from 0012 to 2100, with twenty-four oriented
unit-transfer edges. For each such w its exact ordinary input cylinder is

$$z\equiv r(w)=(2^{19}-\rho(w))3^{-11}\pmod B,\qquad B=2^{20}.$$

This modulus fixes every native division and an odd final value. Given
an input z at a preceding vertex, the least larger input at w is

$$T_w(z)=r(w)+B\left(\left\lfloor\frac{z-r(w)}B\right\rfloor+1\right).$$

The retained potential has the following exact values:

| Word | Native residue r | Potential f |
| --- | ---: | ---: |
| 0012 | 117249 | 1165825 |
| 0021 | 288257 | 1336833 |
| 0102 | 458145 | 1506721 |
| 0111 | 629153 | 1677729 |
| 0120 | 393633 | 2490785 |
| 0201 | 856417 | 1904993 |
| 0210 | 620897 | 2718049 |
| 1002 | 846507 | 1895083 |
| 1011 | 1017515 | 2066091 |
| 1020 | 781995 | 2879147 |
| 1101 | 196203 | 2293355 |
| 1110 | 1009259 | 3106411 |
| 1200 | 811243 | 3956971 |
| 2001 | 455111 | 2552263 |
| 2010 | 219591 | 3365319 |
| 2100 | 21575 | 4215879 |

On every edge v->w the exact check gives f(w)<=T_w(f(v)), and
f(0012)=X. By induction, any increasing native input path has input
at least f(w) at each visited vertex: T_w is monotone. The path

$$0012\to0021\to0111\to0201\to1101\to2001\to2010\to2100$$

attains each displayed potential on it. Therefore the least possible
final input is 4215879>Y. All monotone transfer orders are covered,
and intermediate inputs were not restricted to have paired pasts.

## Scope and verification

The exact evidence reconstructs all residues, all sixteen vertices,
all twenty-four edges, the potential inequalities and the attaining
path, and replays both endpoints and their ordinary paired pasts.
The retained potential is an input certificate, not a cached success.
The smaller seven-vertex case at three labels and sum three passes;
that finite success does not rescue the universal statement.

The current verification record is author mathematics and exact
author replay. An interpolation restricted to pairs on one closed
ordinary source is not refuted by these open native paths. Supplying
such a restriction with useful arithmetic remains an open repair.
