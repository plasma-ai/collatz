---
name: theory/g0_cycles/unit_support/L7896_primitive_offset_support/_proof
desc: |
  Primitive denominator clearing misses the offset primes, but common scaling removes that support distinction and preserves normalized valuation deficits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7896_primitive_offset_support/_proof

***

For a word of length $k$ and sum $A$, the conductor is
$D=2^A-3^k>0$. The word numerator $C$ is odd and prime to 3: its last
term is a power of 2 and all other terms are divisible by 3.
Every rotation has conductor $D$. The carry identity
$2^a C_{\rm next}=3C+D$ and $\gcd(D,6)=1$ imply
$\gcd(C_{\rm next},D)=\gcd(C,D)$.
Thus the reduced denominator $d=D/\gcd(C,D)$ is common, odd, and prime
to 3. Primitive clearing gives odd integer numerators, each coprime to $d$,
and multiplication of the affine equations changes the offset from 1 to $d$.
The fixed offset-$d$ row has state $d$, so every prime of $d>1$ is absent
from all primitive source states.

For any positive odd integer offset $c$, multiply all its ordinary states
and the offset by $t=\operatorname{rad}(c)$. The equations are still literal,
with the same exponents. Every prime of the new seed $tc$ divides every
scaled state $tn_i$. But

\[
 \frac{tn_i}{tc}=\frac{n_i}{c},\qquad
 v_p(tn_i)-v_p(tc)=v_p(n_i)-v_p(c).
\]

Thus normalized unit integrality is unchanged. Support containment cannot
replace it. The same observation for $t=47$ gives the smaller explicit
calibration below.

At $c_0=47\cdot269$ the source is
$269(65,121,205,331)$ and its padded normalization is
$(15181,29093,49961,81263,16027)$. Scale both by 47. The offset is 594221,
the source is as in the statement, and the padded cycle is
$(713507,1367371,2348167,3819361,753269)$. Direct substitution verifies
every adjacent equation $3n+c=2^a y$ in both cycles.
The source state support is $\{5,11,13,41,47,269,331\}$ and the seed
support is $\{47,269\}$. The normalized source is still
$(65,121,205,331)/47$, with 47-adic valuation $-1$ in every state.
The padded state support is $\{7,11,13,17,19,31,47,619,1063\}$;
descendant support is not claimed to be preserved.

A related exact denominator identity for padding is

\[
 \gcd(2^A-3^k,\,2^{A+2B}-3^{k+B})
 =\gcd(2^A-3^k,\,4^B-3^B).
\]

Subtract $4^B(2^A-3^k)$ and use coprimality with 3.
For $B=1$ the two conductors are coprime. This fact does not supply an
integral output for an ordinary unit source.
