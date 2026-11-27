---
name: theory/g0_cycles/L2586_equal_gain_block_injectivity/_proof
desc: Closed block height, an explicit power gap from Rhin with a finite reduction, and uniqueness of an odd integer residue representative.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2586_equal_gain_block_injectivity/_proof

***

Put R=2^e, T=3^l. A positive unit cycle has full homogeneous gain
less than one; hence R>T. Write each block map as (Tx+C_B)/R.
Direct unrolling and positivity of all exponents give

    C_B=sum_(j<l)3^(l-1-j)2^S_j
       <=R((3/2)^l-1)<R(3/2)^l.

At a maximum block-boundary value X the preceding value is at most X,
so RX<=TX+C_max and X<=C_max/(R-T).

We use the bound R-3^l>(3/2)^l/2. It suffices to take
e=e_0=bitlength(3^l)<=2l, since the gap increases with e. For
1<=l<=127, exact integer comparison verifies
2^(l+1)(2^e_0-3^l)>3^l; its smallest ratio to the right side is
4/3 at l=1.

For l>=128, apply the published
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin
proposition, which supplies the all-height exponent 13.3]], to
lambda=e_0 ln 2-l ln 3. The integer coefficient height is
max(e_0,l)<=2l and is at least two. Thus

    lambda >= (2l)^-13.3 > (2l)^-14,
    0<lambda<ln 2<1.

Using 1-exp(-lambda)>=lambda/2 yields

    2^e_0-3^l=2^e_0(1-exp(-lambda))
       >3^l/[2(2l)^14]>(3/2)^l/2.

The final strict inequality follows from 2^l>(2l)^14. Its base is
2^128>256^14, and its induction follows from
(1+1/l)^14<2 for l>=128, verified at the endpoint by
129^14<2*128^14. This states the complete finite reduction;
there is no unspecified asymptotic threshold. Rhin's published
proposition is consumed as stated, not re-proved here.

Combining the height and gap bounds gives 0<X<2R. An odd integer
input x and odd integer output of block B satisfy

    Tx+C_B=R mod 2R,
    x=(R-C_B)T^-1 mod 2R.

Each residue has at most one representative in (0,2R). A repeated
block would therefore have the same actual input at two distinct
aligned positions. The odd Collatz map is deterministic, so that
would contradict primitivity. All aligned block words are distinct.

The actual integer occurrence is essential: a rational residue class
has no analogous least-integer restriction, and an offset c>1
multiplies the height by c. The negative-forcing controls have R<T;
the multiplier-five controls change both the carries and the
power-gap premise. No control is excluded by silently treating
its offset or multiplier as the literal ordinary unit equation.
