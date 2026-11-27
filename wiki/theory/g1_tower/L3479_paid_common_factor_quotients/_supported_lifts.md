---
name: theory/g1_tower/L3479_paid_common_factor_quotients/_supported_lifts
desc: Quotient supported kernels have certified nonzero errors but fail finite paid-price tests; two independent evaluated lifts repair the tested instances.
tags: []
sources: []
created: 2026-10-28T07:10:54Z
updated: 2026-10-28T07:10:54Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/_supported_lifts

***

These are author-recorded arguments and finite checks. They do not prove a
cofinal price or an arbitrary-H1 supplier. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/_proof|quotient description]]
supplies the source, clocks, paid coefficients and common precision used here.

## The supported certificate and its metric

Put N=n+s and remove the known content C_s. The coefficient weights are

    w_j=2^c(j+s)3^b(4n-1-j)/C_s, 0<=j<=2n-s.

There are N=n+s contact rows, at 4n-s,...,5n-1. Their rank is N.
Thus a supported line uses N+1 columns, and a consecutive support is
S={l,...,l+N}, with 0<=l<=n-2s. The full quotient rank is n+1-2s.

Clear each row's denominators and divide its row content. The signed
maximal minors on S, divided by their common gcd, form a primitive integer
kernel vector u. The paid pair is

    Q_j=w_j u_j, P=(QH)_(<4n-s),
    S_full=||Q||_1+||P||_1.

The Euclidean norm of u equals the covolume of the saturated row lattice
of this restricted unweighted matrix. That identity does not identify
||u|| with S_full. At n=10,s=2 and delta_k=1 iff k>=30, the last
supported line has unweighted one-norm bit length 24729 but full paid
norm bit length 56855. Its common precision is 40709 and its exact
error valuation is 40823.

For any increasing support j_0<...<j_N, append an error row with index
5n+t to the N contact rows. Column weights contribute the same
two-valuation to every determinant term. Strict convexity of
a(k)=18k^2+k+3D_k gives

    a(x)+a(x+A+B)-a(x+A)-a(x+B)>0, A,B>0.

Uncrossing an inverted matching decreases its valuation. The increasing
matching is the unique minimum, for both contact minors and the augmented
determinant. Expanding along the error row shows that a nonzero supported
kernel vector satisfies

    v2(c_t)-v2(c_0)=a(5n+t-max S)-a(5n-max S), t>=0,

where c_t=(QH)_(5n+t). All rows except the last retain their indices in
this determinant ratio. Since a(k+1)-a(k)=36k+19+3 delta_k and these
differences increase by at least 33, the error valuations strictly
increase to infinity. The complete dyadic error has valuation v2(c_0)
and is nonzero. Removing row, cofactor or pair content changes only the
common scalar and preserves the valuation differences.

No shifted-source premise is needed. A full spanning family on a larger
support also contains a nonzero error: its rational span contains a
supported Cramer line with that property. This supplies no price for
such a family.

## Finite failures of the consecutive supported price

The evidence reconstructs every consecutive support at n=4,6,8,10 and
s=0,floor(n/5). Write g=v2(error)-bit_length(S_full). The actual
logarithmic gain lies in (g,g+1]. The table gives the largest g over
all consecutive supports, using the exact error valuation.

| n | s | zero tape | delta_k=1 iff k>=3n |
|---:|---:|---:|---:|
| 4 | 0 | -642 | -753 |
| 6 | 0 | -1950 | -2371 |
| 6 | 1 | -2769 | -3482 |
| 8 | 0 | -4296 | -5319 |
| 8 | 1 | -5649 | -7156 |
| 10 | 0 | -7931 | -9849 |
| 10 | 2 | -12561 | -16032 |

The additional tape delta_k=1 iff k>=n/2 has best gains -644, -1944,
-2772, -4300, -5654, -7937 and -12567 in the same row order.
Its flip precedes the smallest source index 2n in these contact
matrices, so it tests a constant contact window, not an interior change.
Each finite case specifies its own infinite tape; this table is not a
cofinal assertion about one tape.

If d is the complete coefficient gcd of P and Q, removing it gives gain

    v2(error)-v2(d)-log2(S_full/d).

Every tested line still has negative gain after this removal. At
n=10,s=2 the best lower gain values are -12515 on zero and -15934 on
the interior tape. The odd part is free at the old precision; the two
part is not.

These failures refute a price claim covering these orders and supports.
They do not refute an eventual price for other supports or prove cubic
asymptotics. Forcing a line removes the class choice but can make
primitive clearing expensive. The full lattice still contains short
independent evaluated vectors in these same instances.

## The two-direction consumer and finite repair

Let ev(P,Q)=(Q(1),P(1)). If H_2(1)=a/b with b>0, two integral pairs
with independent evaluations cannot both have zero error: otherwise
both lie on b p=a q. At least one gives a nonzero integer

    I=a Q(1)-b P(1),
    v2(I)>=E_s^*+v2(b),
    |I|<=(|a|+b)S_full.

Thus two independent evaluated pairs of full norm at most
2^(E_s^*-omega_n), for cofinally many n with omega_n tending to infinity,
exclude every fixed rational bank. A nonzero evaluated pair alone does
not meet this sufficient condition.

The full quotient lattice has these finite witnesses:

| n | s | tape | E_s^* | larger full-norm bit length of the pair | gain lower bound |
|---:|---:|---|---:|---:|---:|
| 10 | 0 | zero | 41300 | 38596 | 2704 |
| 10 | 0 | interior flip at 3n | 41300 | 38790 | 2510 |
| 10 | 2 | zero | 40703 | 38484 | 2219 |
| 10 | 2 | interior flip at 3n | 40709 | 38995 | 1714 |

The construction uses a saturated kernel of all contact rows.
Approximate weights guide reduction; exact unimodular transforms,
original coefficient weights, complete prefixes and evaluated determinants
certify the pairs. These rows are witnesses, not claims about a minimum.

At n=10,s=2, choose the nonzero evaluated vector of smallest full norm
in the reconstructed reduced basis and call it v_1. The excluded
sublattice consists of vectors whose evaluations are parallel to ev(v_1).
Exhaustive enumeration gives these bit lengths:

| tape | full norm of v_1 | minimum full norm outside its evaluated line | gain lower bound |
|---|---:|---:|---:|
| zero | 38483 | 38484 | 2219 |
| interior flip at 3n | 38995 | 38995 | 1714 |

This is a minimum in the complete rank-seven quotient lattice, relative
to the specified line, not to an unknown actual bank line. The evaluated
determinant with v_1 supplies the bank-independent certificate.

For exhaustion, let G be the exact Gram matrix of the Q coefficient
basis and compute G=L D L^T over the rationals, with L unit lower
triangular and D positive diagonal. Integer coordinates z satisfy

    ||Q(z)||_2^2=sum_i D_i(z_i+sum_(j>i)L_(j,i)z_j)^2.

If the best full norm is B, every possible improvement has ||Q(z)||_2<B.
Recursing from the last coordinate enumerates the finite integer
interval permitted by this inequality. Each leaf tests the exact
evaluated-line functional and full P,Q one-norm. The decomposition
identity is checked exactly. Exhausting a node limit fails the evidence;
an incomplete search is not a minimum.

The missing cofinal input is a uniform bound for these two coefficient
lifts. Neither the evaluated-image determinant nor full-lattice volume
alone prices them. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/paid_class_geometry|whole-target sketch]]
keeps this obligation separate from arbitrary-H1 source selection.

## Actual cycle controls

Group a complete shortcut ax+c parity period of length L with k odd
steps at times t_0,...,t_(k-1). Its recurrence source is geometric:

    h_j=C r^j, r=2^L/a^k,
    C=sum_i c 2^(t_i)/a^(i+1), H_2(1)=C/(1-r)=-x_0.

The actual cycles 1,2 for 3x+1; 1 for 3x-1; and 1,3,8,4,2 for
5x+1 have (r,C) equal to (4/3,1/3), (2/3,-1/3) and (32/25,7/25).
Each bank is -1. Their contact matrices have rank one and a two-column
contact vector is proportional to 1-rY. Hence QH is polynomial and
the whole error vanishes. Their dyadic clocks are affine, so strict
convexity does not apply. The first and third real Taylor series diverge
at one; no convergent real comparison is claimed there.

All genuinely short forms on the original constant-bank product controls
remain captured even when the full family has gcd one, and
Delta(s)=9(s-7)/4096 is unchanged. The geometric tests neither replace
those controls nor establish an integer realization of a binary tape.

## Evidence and standing

The owner's evidence/main.py invokes evidence/util/short_lifts.py.
Both reconstruct inputs from formulas and read no cached bases or success
output. The full check covers all tables; --quick covers n=4 supported
lines and the three geometric controls only in this leg. Acceptance uses
integers or rationals and remains active under Python optimization.
The all-tail argument and conditional consumer are mathematical proofs;
finite tail checks do not replace them. All standing is author-recorded,
with no independent review or cofinal pricing conclusion.
