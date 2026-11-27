---
name: theory/g0_cycles/L8630_inverse_paired_precision_stages/_proof
desc: "Complete inverse paired stages at debt six and at odd debt retain one continuing R2 boundary."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:15:00Z
---

# theory/g0_cycles/L8630_inverse_paired_precision_stages/_proof

***

The earlier
[[theory/g0_cycles/L8624_inverse_paired_r2_chain/_index|even-debt valuation-one reduction]]
is related context; the following branches are derived directly.

Let d=6,c=63 and

    M=(Q*3^u-4599)/17, Q>=1, u>=26,

with M a positive odd integer. Stop inverse exploration at

    (6,-M_4,B,B), M_4=(64Q*3^(u-4)-4599)/17.

An exact finite symbolic certificate proves that every other branch
terminates at negative carry and positive debt. There are 125 stage states,
debts 6..10, maximum total depth 25, and exactly one continuing boundary M4.

No Q sampling is used. At inverse depth t and right division sum B write

    M_t=(2^B Q*3^(u-t)+C)/17,
    C_0=(2^b C-17*(2^(d-a+b)-1))/3.

For t<=25<u, divisibility is determined by the constant numerator modulo
three, independently of Q. The certificate enumerates every grammar
predecessor and rejected residue. Debts are at least six. Q is even for an
admitted M, so odd endpoint parity is preserved; an integral row is native.
Even at the weaker lower bound Q=1,u=26, every numerator is positive,
the least being 2008387810377. Larger Q or u only increases it.

`debt_six.py` reconstructs the full table and writes exact constants,
depths, division sums and rejected residues to `output/debt_six.json`.
This proves the all-Q stage in the stated precision window. It does not
prove termination after u falls below the window.

The odd-debt stage is also proved: for u>=4 and M4>0 there are 16 states
and only the same continuing boundary. The common inverse values M,M1,M2,M3
have residues 1,1,2,2 modulo three. M2 and M3 permit only common ones;
side phases involving B cannot take them and stop. M4>0 is equivalent to
M>73c/64, which makes all the intervening common values positive.
The explicit common values are

    M1=(4M-c)/3, M2=(16M-7c)/9,
    M3=(32M-23c)/27, M4=(64M-73c)/81.

For odd d, c=1 modulo three. Rewriting these as
(2^B Q*3^(u-t)-h*c)/17 with h=103,143,101,73 gives the
stated residues. A predecessor of phase B must use exponent two;
once residue two requires exponent one, those side phases terminate.
This accounts for all sixteen phase states. It is a one-stage result,
not termination of every iterated stage.

For case (a), the certificate uses a directed acyclic tree of affine
states, not sampled values of Q. Its explicit checks are retained under
optimized Python. It verifies all grammar predecessor choices and their
rejected modulo-three residues before checking positive lower bounds.
Q is even whenever the initial M is odd, so every integral predecessor
is odd and its exponent is exact. Divisibility by 17 is inherited from
the parent state, since the inverse row only divides by three.
