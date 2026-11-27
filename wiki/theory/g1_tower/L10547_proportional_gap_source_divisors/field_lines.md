---
name: theory/g1_tower/L10547_proportional_gap_source_divisors/field_lines
desc: "Bounded multiplication compresses the forty A-null minima into two field bands."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# theory/g1_tower/L10547_proportional_gap_source_divisors/field_lines

***

Throughout, a is 3 or 5, F=Q(t), t^20=2, O=Z[t], alpha=log2(a),
q=t^26/a, z0=t^295/a^11, z1=t^275/a^10=beta z0, beta=a/2.
Take an integer h>=6 and set m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1.
The actual safe sources (A_delta,B0_delta,B1_delta), their weights
W_delta=2^(X_delta-Xmin) repeated twenty times, and their full integral
image N are those of L3693/L3695. In particular Xmin=(187/25)alpha h^2+O(h).
The five fixed rational descent equations on A define K5 of dimension15.
Identify Q with {source in N: A in K5}, always with the least weighted
Euclidean norm over its real input lifts. Its A-null lattice Q0 is identified
with T={(b0,b1):(0,b0,b1) in N}; P=Q/Q0 has its induced quotient metric.
O_dual denotes the trace dual of O, whereas Q_dual uses this Euclidean metric.
Theta(z)=sum_(j>=0)q^binom(j,2) z^j.

The source construction and all finite tests retain both multipliers.
Changing eta reverses the final affine C, without changing these source
lattices. These auxiliary conclusions do not exclude the bounded-depth
control cycles or prove a fixed-tape exclusion. Only the conditional integer
consumer uses the same original positive integer bank at every prefix.

Use Pi_s,d_h,n_h and T_prime from the [coordinate-divisor proof](_proof.md).

The bounded field action gives an explicit comparison for each field line.
For coefficient Euclidean norm on F^s, multiplication by t^j,
0<=j<20, permutes coordinates and multiplies each by either1 or2.
It has operator norm at most2. For a nonzero vector v on an F-line,
the twenty vectors v,tv,...,t^19 v are real-linearly independent.
Any O-stable lattice on that line therefore has

    lambda20 <= 2 lambda1.                            (BAND1)

Minkowski's second theorem now gives, uniformly over every such lattice L,

    lambda_j(L) asymp covol(L)^(1/20), 1<=j<=20.       (LINE)

The comparison constants depend only on the fixed dimension and coordinate
norm, not on the field line or its coefficient ideal. This argument also
gives, for any O-stable rank20s lattice in F^s,

    lambda_(20j) <= 2 lambda_(20(j-1)+1), 1<=j<=s.    (BAND)

Indeed 20(j-1)+1 real-independent short vectors have F-span of
dimension at least j. Choose j F-independent ones and take all their
twenty multiples. This produces 20j independent lattice vectors of
at most twice the original radius.

The same operator bound holds in the ORIGINAL weighted input quotient
metric: weights are constant on each set of twenty field coordinates,
the source map is O-linear, and multiplication by t preserves its
kernel. Taking the infimum over real input lifts gives the factor2.
The A-null submodule is O-stable. Thus Q0 has exactly two such bands;
no such assertion is made for Q, whose K5 descent is not O-stable.

From L10546's exact covolume and (BAND), writing alpha=log2(a),

    log2 lambda1(Q0)+log2 lambda40(Q0)
         =(83/15)alpha h^2+o(h^2).                   (BANDVOL)

The coordinate-divisor lower bound now gives the new cofinal upper bound

    log2 lambda40(Q0) <= (1121/360)alpha h^2+o(h^2),

while log2 lambda1(Q0)>=(871/360)alpha h^2-o(h^2). In log coordinates
the distance of either extreme from the common mean (83/30)alpha
is at most (25/72)alpha h^2+o(h^2). In particular the full remaining
A-null shape question is a gap between two field lines, not forty
unrelated minimum estimates. This is a proved improvement, but the
upper bound is still much larger than the Q55 target8/15.

Write r=h-D and T'=T_prime. For this lattice the same reasoning gives

    log2 lambda1(T')+log2 lambda40(T')
         =alpha r^2+o(h^2).

Its integrality gives lambda1>=1, hence the weak but unconditional
upper bound log2 lambda40<=alpha r^2+o(h^2). To close FLAT(Q0) by
this route still requires lambda1(T')>=2^[alpha r^2/2-o(h^2)].
The retained field-action evidence verifies O
stability of the actual transformed lattice, independence of twenty
orbit vectors, and the factor2 norm bound. This is not inferred from
the apparent flatness of the finite LLL bases.

Equivalently, for any projective field line w in F^2, let
L0(w)=Fw cap O^2 and Lh(w)=Fw cap T'. Put

    Hline(w)=log2 covol(L0(w))/20,
    Jline_h(w)=log2 [L0(w):Lh(w)]/20.

By the one-field-line comparison, uniformly over all w,

    log2 lambda1(T')
      =inf_w (Hline(w)+Jline_h(w))+O(1).              (TRADEOFF)

The infimum contains the line of a shortest lattice vector, so there
is no unproved density or compactness assertion. This is the exact
paid tradeoff evaluated by the retained rational interpolation tests. A bound
only for Hline, or only for Jline, is insufficient. Its uniform lower
bound at alpha r^2/2 remains OPEN, not false. It is still an A-null
subproblem and does not supply the full integral A-lift coset theorem.
