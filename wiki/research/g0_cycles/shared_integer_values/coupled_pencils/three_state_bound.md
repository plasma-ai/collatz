---
name: research/g0_cycles/shared_integer_values/coupled_pencils/three_state_bound
desc: >-
  A fixed elimination proves gcd(D,Pcal_3)=g<D for every odd two-mark lane period prime to three, with all valuations retained.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:40:00Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/three_state_bound

This is the full author proof of [[theory/g0_cycles/L2524_three_state_lane_content/_index|L2524]]. It depends on the [[research/g0_cycles/shared_integer_values/coupled_pencils/carries|least-carry theorem]], the [[research/g0_cycles/shared_integer_values/coupled_pencils/shadows|residual factorization]], and the [[research/g0_cycles/shared_integer_values/coupled_pencils/pencils|coefficient-content consumer]].

## The uniform statement

Take U=(0,0,1) and assume V has exactly two distinct marks a,b. This is the full
family ell>=5 odd and prime to three, with no restrictions on their
spacing, parity, or whether the last block is marked. These are
primitive literal positive sources with minimum greater than 54,
by the retained factor and height arguments.

Use H,R_0,R_1 from the residual formulas and put P_2=P_(b_2), U_2=P_d,
c_j=2^T15, c_16=2^T16. Let V^- be the block polynomial of V_(j-1).
The exact third residual is

    R_2=(P_2 G_3+U_2 B^2)G_ell
                         +(c_16 V_ell+3X^16 V^-)G_3,
    P_h2=H R_2.

The closing shift must be kept:

    Z V^- = B V_ell + v(Z^ell-B^ell),  v=V_(ell-1) in {0,1}.

Consequently

    c_j X^2 R_2 - (c_16 X+3B)R_0 = E_v G_ell,
    E_0=[c_j X^2 P_2-(c_16 X+3B)P]G_3
                         +[c_j X^2 U_2-(c_16 X+3B)c_i]B^2,
    E_1=E_0+3c_j X(Z-B)G_3.

Together with R_1-2R_0=-C G_3G_ell, these are two fixed polynomial
constraints on a common residual root. The degrees are 16 for C,
51 for E_0, and 52 for E_1. Exact resultant cores factor as follows;
every displayed prime occurs to exponent one:

| last mark v | prime factors of core Res(C,E_v) |
| --- | --- |
| 0 | 5, 13, 71, 14303, 201877720228013, 30631595310382309781821 |
| 1 | 5, 13, 23, 71, 14303, 49068703, 46769376341, 1534004600886507923 |

The evidence constructs the integer resultants, verifies the complete
products and retains recursive Lucas certificates for these primes.
It also computes the needed finite-field gcds and multiplicative
orders. The following argument covers all primes and full powers.

First consider p|S, where D=H(3)S. Such a prime is not two or three.
If an upper-anchor root also annihilates G_3 or G_ell, the respective
relations alpha^51=B^3 or alpha^(17ell)=B^ell, combined with
alpha^(51ell+1)=3B^(3ell), force alpha=3. If G_3(3)=0 then B/A has
order three, G_ell(3) is nonzero, and
R_0(3)=c_i(3) B^2 G_ell(3) is nonzero. If G_ell(3)=0, G_3(3) is
nonzero and R_0(3)=c_j*3*V_ell(3)G_3(3) is nonzero: V_ell(3)
contains the sum (B/A)^a+(B/A)^b, which cannot vanish because B/A
has odd order dividing ell (including the order-one case). Thus no
joint residual root is lost by dividing these geometric factors.

Every remaining joint root must annihilate both C and E_v and hence
its prime must be in the displayed finite list. At 13 and the three
large primes excluded below, B/A has even order, so they cannot
divide D for odd ell. Specifically these orders are

    13: 12,
    30631595310382309781821: 6126319062076461956364,
    49068703: 49068702,
    1534004600886507923: 1534004600886507922.

At p=201877720228013 the gcd of C,E_0 has its only root
alpha=69949729311614. The order of B/A is s=50469430057003,
while alpha/3 has order 4s. Divisibility p|D forces s|ell, whereas
the upper-anchor condition would require 4s | 51ell+1, impossible.
For p=46769376341 the only root of gcd(C,E_1) is 6108532112;
the corresponding orders are s=11692344085 and 2s, giving the same
contradiction. All these order statements are checked using complete
factorizations of p-1.

At 5,71,14303 the only common correction root is alpha=3. At 23,
which occurs only in the v=1 list, it is also alpha=3; if 23|S,
B/A has order eleven and G_ell(3)=0, already excluded above.
Therefore any residual pencil divisor within S is supported only
at a true root at one of 5,71,14303.

For full powers, B-A=5*71*14303 is squarefree. For any of these
three primes, v_p(S)=1+v_p(ell). If p|ell then G_ell(3)=0 and
R_0(3) is a unit, so the residual pencil misses p entirely. If
p does not divide ell then v_p(S)=1, and true-content retention
gives exactly the same p-part as gcd(S,R_0(3)). This proves

    gcd(S, core(content Res(F_+,R_0+T R_1+U R_2)))
                         = gcd(S,R_0(3)).

The common factor H contributes precisely H(3) to the full pencil
core, since core Res(F_+,H)=H(3). Multiplying back gives the claimed
full-power identity

    gcd(D,Pcal_3)=g

for every source in this two-mark family, including primes shared
between H(3) and S. No statement about roots over Q replaces the
finite-prime argument.

There is an explicit strict estimate in this family as well:

    gcd(S,R_0(3)) divides B-A,
    g <= H(3)(B-A) < H(3)S = D.

To verify the first assertion independently, primes in D_3 outside
D_1 have order three and miss R_0(3); primes in D_ell outside D_1
have odd order and miss the two-mark sum. At primes of D_1 the
valuation discussion just given leaves at most their one original
power. Here D_j=B^j-A^j. The second assertion follows from S>B-A.
This entry-only estimate already excludes integer cycles in this
family. The new work is a uniform bound on an actual coupled
certificate, despite all the separate-norm surplus constructions.
It does not make the family a decomposition of all possible words.

`evidence/util/third_state_probe.py` is the failed constant-boundary first test and
records the 71 and five shadows disappearing in the third state.
`evidence/util/third_state_algebra.py` proves the corrected two-boundary formula,
checks all eight local traces, the promotion ladder, both E_v
identities, every exceptional prime and its order, and replays five
full literal words, including closing-mark cases. Its finite
algebraic certificates are independent of ell; the full-word tests
are checks on the implementation, not the source of uniformity.
