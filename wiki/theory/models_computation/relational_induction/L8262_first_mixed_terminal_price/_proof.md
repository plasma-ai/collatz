---
name: theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/_proof
desc: "Native block divisibility bounds the coefficient, while a terminal head 2 forces a long contraction run."
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/_proof

***

Use E(x)=x/2 and O(x)=(3x+1)/2 on their native parity guards.
The full source word and its coefficient are

    W=OOE V^r B^(7t) P,
    V=OOOOEOOOEEE, B=EO V^5, P=OOEOOEEEOOEOEEEO,
    lambda=(3^10/2^19) rho^r beta^t,
    rho=3^7/2^11, beta=3^252/2^399.

Here r>=37,t>=1, n follows W to k, and k>n. The original input has

    n=(2^(11r+3)w0-47)/3, w0 positive odd.

These are precisely the identities and full guards supplied by
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261 and its stated provenance]].

## Two lower bounds supplied by the native prefix

Put A=3^36, D=2^57, delta=A-D and

    C=70*3^35-17D, xi=C/delta.

The affine map of B is (Ax+C)/D. Exact integer comparison gives

    17<xi<200, rho^37>4.

The initial formula gives n>2^(11r). Every physical word has positive
carry here, so k>lambda*n. Since beta>1 and 3^10/2^19>1/16,

    k>3^(7r)/16.                                      (1)

For the second bound let x be the actual source just before B^(7t),
and x' its value just afterwards. The positive integer

    M=delta*x+C

is divisible by D^(7t): under one B it is multiplied by A/D, and A
is odd. Hence delta*x'+C=A^(7t) M/D^(7t)>=A^(7t). The last word P
has affine map (6561x'+57317)/65536. Since delta<A, 6561/65536>1/16,
and (6561/65536)xi-57317/65536<32, this gives

    k+32>3^(252t-36)/16.

Equation (1) implies k>32, so

    k>3^(252t)/(32*3^36).                            (2)

The divisibility of M is essential. An arbitrary real or independent
word pair would not supply (2).

## The accumulated coefficient costs less than a small power of k

Exact integer inequalities give

    rho^100<3^7, beta^100<3^252,
    (3^10/2^19)^100 * 512*3^36 < 1.

Combining these with (1) and (2) yields lambda^100<k^2, or

    lambda<k^(1/50).                                 (3)

The carries must also be retained. Direct composition gives

    k=lambda*(n+47/3+(8/9)(xi-17)rho^(-r))
      +(57317-6561xi)/65536.

The final constant is negative. Since rho^r>4 and xi<200, the added
input constant is less than 64. Consequently

    n>k/lambda-64>k^(49/50)-64.                       (4)

This bound applies to the displayed full prefix only. A later return
cannot inherit (3) merely by renaming its parameter k.

## The terminal head forces a much smaller source

The original terminal formula

    k=(19683Y-54220)/65536

implies k=2 modulo 9. Thus w=(k+1)/2^s has v3(w)=1. In the
complementary state 4u+1=3^(s-1)w, so u=2 modulo 3. Division by
4^j preserves that residue, proving v=2 modulo 3 and excluding v=1.

Now suppose v=2, so u=2*4^j. Then

    3^(s-1)w=2^(2j+3)+1,
    k+1=2^s*(2^(2j+3)+1)/3^(s-1).                  (5)

For odd b, v3(2^b+1)=1+v3(b). One elementary proof first factors out
the part of b coprime to 3, which leaves the valuation unchanged,
and then uses x^3+1=(x+1)(x^2-x+1): for x=-1 modulo 3 the second
factor has valuation exactly one. Applying this to b=2j+3 and (5)
gives s=1+v3(2j+3). In particular 3^(s-1)<=2j+3, and s>=2 gives

    k+1>32*4^j/(2j+3),   k<12*4^j.                 (6)

The second inequality uses 2^s/3^(s-1)<=4/3. By (1), r>=37 and
3^259>16*12*4^63, it forces j>=64.

For every integer j>=64, 2j+3<=2^(j/8). At j=64 this says
131<=256; induction follows from (133/131)^8<2. Therefore (6) gives

    k>16*2^(15j/8).

The source endpoint is z=2*3^(j+2)+2. Since 3^5<2^8,

    z<20*2^(8j/5)<k^(9/10),                         (7)

where the second comparison holds already at j=64 and its exponent
margin grows with j. Finally (1) implies k>2^100, and hence

    k^(49/50)-64>k^(9/10).

Equations (4) and (7) prove z<n. The conclusion concerns the actual
source endpoint and the unchanged original integer n.

## Limits and controls

This is a terminal-boundary lemma, not complete mixed-state coverage.
It does not assume that such terminal guards are nonempty for every r,t,
and no finite relaxed inequality test supplies an integer witness.
The proof needs only the necessary conditions of an actual terminal.
It cannot be applied after additional unpriced returns without proving
their coefficient and carry bounds again.

The +1 carry, the specific native prefix and k=2 modulo 9 are consumed
explicitly. No corresponding statement is inferred for 3x-1 or 5x+1;
their required m=3 disjoint-cycle controls remain unresolved. Verification
is author-recorded; the infinite statements follow from the inequalities
and divisibility argument above.
