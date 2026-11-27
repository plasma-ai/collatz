---
name: research/g0_cycles/coupled_height_excursions/height_strip/maximum_selector
desc: "The maximum source choice exposes an exact divisibility gap; crossing, boundary and interior repairs have distinct tested scopes."
tags: []
sources: []
created: 2026-10-27T00:42:45Z
updated: 2026-10-27T03:11:31Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/maximum_selector

***

## The positive candidate and its missing input

[[theory/g0_cycles/L2128_maximum_selector_forcing_error/_index|L2128]]
constructs a positive closed half word by choosing the larger
normalized source value. At each order crossing it retains the
literal forcing error

$$C_i=2^{\alpha_i}|U_{i+1}|,\qquad
D z_0=d\rho(v)+\Omega,\qquad
\Omega=\sum_i3^{t-1-i}2^{\sum_{j<i}v_j}C_i.$$

The literal rational target lies strictly below the chosen physical
source values. For an ordinary source, its ordinary target criterion
is exactly $D\mid\Omega$. A single upward crossing yields the simpler
criterion $D\mid|U_{i+1}|$. Closing and positive exponents hold for
arbitrary height changes; divisibility remains unproved.

For an ordinary unit crossing, the outgoing magnitude is
$(2^H-3u-1)/2^{\nu_2(3u+1)}$, with $0<3u+1<2^H$.
The upward fold is legal and the downward fold has negative exponent.
This consumes ordinary U and forcing 1; it does not by itself consume
ordinary S or complete source closure.

## Required controls

The [evidence](evidence/_index.md) recomputes these rational unit controls:

| Source | Outgoing magnitude at sole crossing | Source denominator | Maximum target denominator |
| --- | ---: | ---: | ---: |
| (t,a)=(10,16) | 1 | 6487 | 6487 |
| (t,a)=(23,37) | 1 | 43295774645 | 43295774645 |
| W915, (t,a)=(9,15) | 1 | 2617 | 13085 |
| L1081 | 769/499 | 499 | 13 |
| L1077 retained template | 449443/439291 | 37338417127 | 84997 |

The first three have ordinary U and nonordinary S. L1081 has ordinary
S and nonordinary U. None has both coordinates from an ordinary
unit source. W915 has unit minimum $4199/2617>1$ and
$\Omega=31104$, coprime to D=13085. Its target introduces a factor
five absent from the source denominator. Thus ordinary U, rational
values above one and the exact crossing formula do not supply it.

The local pair (329,41) has H=3,U=1 and next values (247,31).
Its upward fold gives $32\cdot31=3\cdot329+1+4$; the retained
error is essential. Neither this pair nor inverse congruences closes
an ordinary source.

The padded construction
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|L1077]]
has a different target identity:

$$P=(u,4,1,z,B,7),\quad Q=(u+1,3,1,z,B,1),$$

$$v=(u,3,3,z-1,B,4),\qquad \rho(P)+8\rho(Q)=9\rho(v).$$

In the box u=1,...,4, z=2,...,5 and padding
empty, (1), (2), $1^6$, $1^{10}$, $1^{20}$, (1,2,1), (3,1,2),
there are 23 instances with $3^t<2^a<4^t$. The known target
denominator divides the source denominator in all of them; the
maximum target has this property in 21. For u=4,z=2,B=$1^6$,
the source denominator is 873333090299, the maximum target
denominator is 1920005 and the known target denominator is 384001.
The unit-normalized source minimum is below one. This refutes an
unrestricted denominator-transfer advantage of the maximum choice,
not a statement about ordinary unit sources. L1078 obstructs a
different padding and does not refute L1077.

## Tested enlargements

At forcing d=103427, the primitive ordinary source

$$w=(1,1,1,1,3,1,3,2,1,1,1,4)$$

has (t,a)=(6,10), D=295 and minimum 263069. Its crossings are
0,3,5 with outgoing magnitudes 37170,3835,4307. The maximum word
(3,1,1,2,1,2) has error 78877808, not divisible by 295.
Switching upward only at crossing zero gives (3,1,1,1,3,1),
error 72258480 divisible by 295, and ordinary target start 811639.
All odd crossing subsets and both initial labels give six legal
choices, three integral. A failed maximum choice therefore leaves
other crossing choices available.

Allowing every boundary height $q_i\in\{0,H_i\}$ also permits
changes away from order crossings. For W915 at ordinary forcing
d=2617, the sole crossing candidate fails, but one of sixteen boundary
choices succeeds:

$$q=(0,0,0,0,0,0,0,1,0),\qquad
v=(3,1,1,2,1,2,2,2,1),\qquad y_0=19733.$$

This enlargement is still insufficient in general.
[[theory/g0_cycles/L2129_boundary_height_sufficiency/_index|L2129]]
exhausts all eight boundary choices of the forcing-47 source at
(8,14), none integral, while its interior q gives an ordinary target
of primitive period four. The tested repair thus requires interior
heights. It is not a unit-source supplier.

The forcing-59 sources fail both maximum and boundary choices and
have empty half cells. They do not refute a unit-only claim.
The 3x-1 cycles through 5 and 17, negative 3x+1 cycles through
-1,-5,-17, and 5x+1 cycles through 13,17 have coprime primitive
totals and fail the even-even antecedent. Negative cycles also fail
positivity. Repetition cannot turn these into primitive controls.

## Exact remaining link

The full strip allows $0\le q_i\le H_i$. Its unit target test is

$$D\mid\sum_i3^{t-1-i}2^{A_i+q_i},\qquad
A_i=\sum_{j<i}\alpha_j.$$

The open input is a compatible choice satisfying that congruence,
the cyclic boundary and positive target exponents, derived from
both ordinary coordinates of the same source. The maximum error
identifies what a correction must remove, but neither crossing
subsets nor boundary choices are known to remove it universally.

The full-strip supplier is sufficient for the original selector.
The converse needs a theorem placing some occupied half-cell target
in the particular source strip; none is known here. The rational
(23,37) control refutes unrestricted rational completeness only.
The boundary-orientation and distributed literal-Y approaches retain
their separate open inputs.

The [signed-carry continuation](carry_selection/_index.md) retains
the full error for arbitrary interior q. Writing B for the larger
normalized source coordinate and R for the target, the allowed
carry k=B-R lies in B-S<k<B; it need not be nonnegative. The
refutation of L2131 uses a fully ordinary forcing-5063 example with
a unique integral target and six negative carries. L2130's cyclic identity remains
valid there, whereas bounding R by B would discard the target.
This repairs the domain of the correction argument without
supplying a universal ordinary unit correction.
