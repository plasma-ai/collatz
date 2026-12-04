---
name: theory/g0_cycles/unit_support/L10646_repeated_fundamental_itineraries/_proof
desc: |
  Every finite repeated exponent word has arbitrarily large ordinary representatives whose full Pell indices are all one.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10646_repeated_fundamental_itineraries/_proof

***

**Verification record.** Author-recorded, tier 0.

Fix w=(a_0,...,a_(k-1)), put A=sum a_i,
E_i=sum_(h<i) a_h, C=sum_i 3^(k-1-i)2^E_i and D=2^A-3^k.
The integer D is odd and nonzero. The closed affine word has unique
rational fixed point C/D. Every rotated numerator is odd, so this
rational tuple, interpreted modulo powers of two, has the prescribed
valuations exactly.

Put M=2^(RA+1), and let x be the residue of C/D modulo M with 0<=x<M.
It is odd. Every n_0=x+Mq with q>=0 follows w repeated R exactly.
Indeed, after i steps the difference from the corresponding rational
fixed-word state is divisible by 2^(RA+1-E_i); the latter exponent is
at least one through the last state. The next rational state is odd,
so the integer successor is odd and no extra factor of two occurs.
Here E_i uses the repeated word. Equivalently, the resulting states are

    n_i(q)=n_i(0)+3^i 2^(RA+1-E_i) q,  0<=i<=Rk.

These are increasing affine functions with positive integer slopes.
Two classes of q modulo 3 avoid 3|n_0; every later state is automatically
nonzero modulo 3 because 3n_i+1 is. Positivity follows from the ordinary
map on a positive start.

For an integer trace Y>1, write its unit as x+y sqrt(d), with d squarefree
and x,y positive integers. The least positive integer-coefficient norm-one
unit generates all such units: divide by its powers until the quotient
lies between one and that least unit, and use leastness. If Y has full
index greater than one, a prime p divides that index and Y=T_p(V), V>=2,
where T_p is the Chebyshev polynomial. For p=2 there are O(sqrt X) possible
Y<=X. For odd p, set v=V+sqrt(V^2-1)>2V-1. Then

    2T_p(V)=v^p+v^(-p)>(2V-1)^p.

Also T_p(2)>2^p for p>=2, so p<log_2 X when T_p(V)<=X. Summing the
bound V<((2X)^(1/p)+1)/2 over the possible odd primes gives
O(X^(1/3) log X) bad traces. Thus the nonfundamental traces have density
zero.

On 0<=q<=Q each of the finitely many traces 6n_i(q)+1 has size O_w,R(Q).
Its nonfundamental values exclude o(Q) choices of q. Their finite union
still excludes o(Q), whereas the two allowed residue classes contain
2Q/3+O(1) choices. Arbitrarily large admissible q remain. This proves
the assertion for all words and repeat counts, independently of a search.

The evidence tests all 120 words of lengths one through four on {1,2,3},
each repeated three times, and finds a representative with q<=2. It
checks the index predicate against continued fractions for the 80 odd
n<160. These are finite first tests of the proof.

## Exact return remains a separate hypothesis

For positive D, reduce C/D=c/d. A nonperiodic representative satisfies

    d n_0-c=M z,  z a nonzero integer.

If M>c then n_0>0 forces z>=1 and n_0>=(M+c)/d. Thus an exact-return
argument with a height restriction is not refuted by this construction.
The start varies with w and R. The theorem does not give a cycle, a
single infinite orbit, or a proper-row supplier for a closed source.

The trace is that of the positive unit-offset multiplier-three row of
one ordinary integer path. The native 3x-1 and 5x+1 cycles are compatible
with all-fundamental rows; no cycle exclusion is inferred for those maps.
Literal rational unit-3 cycles have nonintegral row traces and do not
meet the integer-path hypothesis.
