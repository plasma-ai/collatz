---
name: theory/g1_tower/L3371_mixed_window_value_width/_proof
desc: "Exact mixed-window value width, agreeing-bank pin and correctly initialized nested payment."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:31:04Z
---

# theory/g1_tower/L3371_mixed_window_value_width/_proof

***

Use the full-source mixed window of [[theory/g1_tower/L3370_mixed_window_optimizer/_index|L3370, which defines and computes the full-window lift norm]], with
positive h_j, full partial sums S_j and y_j=Y+S_j. Its coefficient
vectors satisfy h dot z=0. Define

    K=max_(i<j) |y_i*h_j-y_j*h_i|/(h_i+h_j).                  (1)

## Exact value width

The exact operator norm of z -> y dot z on this hyperplane with its
coefficient one-norm is K. For a proof, split z into positive and
negative coordinates. The equality h dot z=0 permits transport of
the positive h-weight to the negative h-weight. It expresses z as
a nonnegative sum of vectors h_j*e_i-h_i*e_j with no cancellation in
one-norm. The value-to-cost ratio is bounded by the maximum of the
two-coordinate ratios (1), and the maximizing pair attains it.

Consequently, the least real coefficient cost of value one is 1/K,
provided K>0. With full source price Pi=|Y|+sum |f_m|(2/a)^m,
all |y_j|<=Pi and hence K<=Pi. If every chart current in the window
is positive, every y_j>0 and the inequality is strict. In the positive
three source Pi=Y+S_final; in the signed source the absolute price
must still be used. The same positive-chart conclusion holds in the
five control with its actual bank residue retained.

Suppose rho=Y modulo M=2^E for an integer bank Y. Let D_min be the
complete root-excluded minimum in Gamma_E and let N_window denote
the cheapest full-window lift. Then

    M/K <= D_min <= M/K + N_window(1,-Y)/2.                  (2)

For the lower bound, a nonroot lattice value is a nonzero multiple
of M and |Yu+v|<=K*N_window(u,v). For the upper bound, take a real
minimum lift of value M and round its image slope u to the nearest
integer. The image changes by at most one half of (1,-Y), giving an
integral image of the same value M and the displayed extra cost.

Thus the fully paid agreeing-bank minimum obeys

    D_min*Pi/M >= Pi/K > 1                                  (3)

in positive-chart windows. This is an exact floor for this specified
family and price, not just a tested Euclidean lift. It is compatible
with margins tending to zero from below. It does not refute L1467
or a cofinal argument that uses the impossibility of actual H1.


To make the transport proof explicit, let P={i:z_i>0}, N={j:z_j<0}
and T=sum_(i in P)h_i*z_i=sum_(j in N)h_j*(-z_j). For a nonzero z,
T>0. Put f_ij=(h_i*z_i)*(h_j*(-z_j))/T. Then

    z=sum_(i in P,j in N) f_ij/(h_i*h_j)*(h_j e_i-h_i e_j).

Every summand has the same coordinate signs as z, so their one-norms
sum to ||z||_1. Each value-to-norm ratio is at most K, and a maximizing
pair attains K. If K were zero, y would be proportional to h, making
the three rows 1,S,h dependent. Thus the rank hypothesis implies K>0.

Strictness when all y_j>0 follows for each pair from
|y_i h_j-y_j h_i|<max(y_i,y_j)*(h_i+h_j)<=Pi*(h_i+h_j).
There are finitely many pairs. The pin's rounded image is integral
because its value remains the integer M and Y is integer; it is a
nonroot vector of Gamma_E. The triangle inequality for the quotient
norm pays the displacement along (1,-Y). This proves both bounds.

## Initialization and nested windows

The best mixed-window ratio r=M/(Pi*D_min) has the valid initialization

    r >= 1/(Pi*N_window(0,1)),                               (8)

because (0,M) is an eligible image. This is the bound for this
restricted family; an unrestricted endpoint optimum does not supply
a lower bound for a restricted family's ratio. It also does not
initialize an arbitrarily chosen, more expensive certificate.

For nested windows and nondecreasing precisions E' >= E, the embedding
of every old polynomial followed by multiplication by 2^(E'-E)
gives

    (r'*Pi') >= r*Pi, or r'/r >= Pi/Pi'.                     (9)

This controls the losses of the best family by the actual source
price growth. It does not force effective precision to grow, since
the inherited image may retain the same primitive direction.
It does not assert a fixed gain at deep blocks.


The inclusion for nested windows is an inclusion of polynomial families
in the same original source; old coefficients embed by q^k/2^k at a
larger degree with exactly the same image and cost. The congruence
scaling works because both residues are reductions of the same bank.
No claim is made for unrelated windows or unrelated congruence residues.

## Exact limitations and controls

For an exact root witness, use the positive orbit of seed27, Y=28.
Its consecutive block types (1,1),(2,1) give, at E=16, a Gaussian
first vector (1,-28). Its paid coefficient cost is
461766656/59049<65536, but its actual value is zero. The complete
nonroot minimum instead has paid cost 27867873280/59049>65536.
Thus merely promoting a short vector to a nonroot certificate is
false even with the complete mixed lift and original price.


The theorem is rational norm geometry for every source with positive h.
For signed-three use the full absolute Pi; for five retain the chart
bank residue. Positivity is used only for the strict inequality K<Pi.
Agreement uses one integer bank. These assumptions do not provide an
H1-specific arithmetic upper estimate, and the floor is not a refutation
of L1467 or of a contradiction argument under hypothetical actual H1.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/paid_ratios|The paid-ratio analysis retains the arbitrary-scheme initialization counterexample and a separate actual-source failure of gain 1.01 at every qualifying block]].
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/gaussian_calibration|The fixed-word Gaussian estimate succeeds at a known mismatching bank, with its exact root exclusion and limited scope]].
