---
name: research/models_computation/relational_induction/top_bit_trace/word_carries
desc: "Exact word saturation expressed through the complete original head terminal equation, with the unproved cross-word charge isolated."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/models_computation/relational_induction/top_bit_trace/word_carries

***

Let W have length L>=1 and affine data (A,C,D), where A=3^k,
D=2^L. Put J_W(x)=(A-D)x+C. Endpoint integrality forces every
intermediate parity guard, and

    J_W(f_W(x))=(A/D)J_W(x).

For J_W(x) nonzero the exact consecutive native copy count is
floor(v2(abs(J_W(x)))/L). If A>D and x>0 this displacement is
positive, so repetition terminates. If J_W(x)=0, the word fixes x
and the macro must retain that cycle, not declare it finite. This
local mechanism is already used in
[[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|the paired-return recharge calculation]].

## Original-conditioned identity

Retain n=2^b+h, the actual source prefix F of length ell with affine
data (A_F,C_F,2^ell), and the original head's full certificate G of
length t and odd count d, ending at 2. The exact terminal equation is

    3^d h+C_G=2^(t+1).

Define the integer

    N_W = (A-D)*[A_F*(3^d*2^b+2^(t+1)-C_G)+3^d*C_F]
          +3^d*C*2^ell.

Substitute 2^(t+1)-C_G=3^d h and
A_F*n+C_F=2^ell*T^ell(n). This proves

    N_W=3^d*2^ell*J_W(T^ell(n)).

When it is nonzero, v2(abs(N_W))-ell gives the current word's
displacement valuation exactly. All variables refer to the same original
n,h; the consumed head prefix remains inside G. This is an algebraic
identity, not an upper bound. It supplies no comparison between the
valuations for two different words after a switch.

The source carry updates exactly at each native O or E. Every actual
earlier r,t guard of a source history stays imposed on F. Allowing an
independent local source value, dropping a consumed head prefix, or
resetting n would change the problem.

## Tested change of word

For the family in
[[theory/models_computation/relational_induction/L8265_postprefix_center_recharge/_index|the post-prefix recharge theorem]],
the two relevant prefixes have data

    ell=b:   A_F=9^(q+1), C_F=5*9^(q+1)-38*8^q;
    ell=b+3: A_F=9^(q+2), C_F=5*9^(q+2)-286*8^q.

With W=OEO at the first state, and W=OOE at the second, the
original-conditioned valuations are 4 and 3r respectively. The finite
head certificates for r=1,2,3,4 are replayed in the
[[research/models_computation/relational_induction/top_bit_trace/evidence/_index|exact evidence]].
Thus the identity survives across the true split, while a monotonicity
inference from it fails.

The next unresolved input is a global bound relating these successive
N_W values to the fixed original certificate G, sufficient to force a
paid source point within its allowed budget. Alternatively a different
paid relational composition may replace the budget rule. No inequality
of either kind is proved. The fixed-center and remaining-head scalar
repairs are refuted in the
[[research/models_computation/relational_induction/top_bit_trace/failures|failed-inference record]].

## Native cycle controls

The zero-displacement cases (x,W)=(1,OE) for 3x+1,
(5,OOE) for 3x-1, and (13,OOOEEEE) for 5x+1 have affine
data (3,1,4), (9,-5,8), and (125,39,128). Each is replayed natively.
The nonzero-displacement countdown does not erase these cycles or
prove convergence for either control map.
