---
name: theory/g0_cycles/L2446_cluster_window_literal_descent/_proof
desc: "Six affine identities, a complete cyclic cluster partition and full-conductor transfer give ordinary primitive exit descent."
tags: []
sources: []
created: 2026-10-27T16:20:01Z
updated: 2026-10-27T16:20:01Z
---

# theory/g0_cycles/L2446_cluster_window_literal_descent/_proof

***

For a positive exponent word w=(a_0,...,a_(K-1)), write

    A=sum a_i,  N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^(a_0+...+a_(i-1)),
    D(w)=2^A-3^K,  f_w(x)=(3^K x+N(w))/2^A.

Concatenation is in chronological order: f_(uv)=f_v composed with f_u.
The ordinary source has D(w)>0 and D(w) divides N(w). Its full
primitive turn, not a repeated presentation chosen for a convenient
coding, supplies the rank to be decreased.

## The cluster identities

Put H(x)=(9x-11)/8 and G(x)=(2x-5)/3. Define positive words

    S=(1,2,1),       R=(1,1,1,2,3),
    C_P=(1,1,2,3),   C_Q=(1,1,1,1,5).

Direct affine composition gives

    H f_P = f_(2,1) H,                 H f_Q = f_(1,1,3) H,
    G f_(JQ) = f_R G,                  f_S G = H,
    G f_(PJQ) = f_(C_P) H,             G f_(QJQ) = f_(C_Q) H.       (1)

For example N(JQ)=373, D(JQ)=13, and N(R)=227, so the third
identity has numerator (2*373-5*13)/3=227. Also f_S(x)=(27x+23)/16,
which gives the fourth identity immediately. The remaining identities
are rational affine equalities, with no source residue discarded.

For B=P or Q and every m>=1, (1) implies

    H f_(B(JQ)^m) = f_(C_B R^(m-1) S) H.                       (2)

Indeed, after the first BJQ use the last two identities in (1), then
iterate G f_(JQ)=f_R G, and finally use f_S G=H. This proves the
formula for arbitrary m; a finite list of tested cluster lengths is
unnecessary for its coverage.

The complete source and target dictionary is

| Source | Target | Length, sum | Source exits minus target exits |
| --- | --- | --- | --- |
| P | (2,1) | 2,3 | 0 |
| Q | (1,1,3) | 3,5 | 1 |
| P(JQ)^m | C_P R^(m-1) S | 2+5m,3+8m | m |
| Q(JQ)^m | C_Q R^(m-1) S | 3+5m,5+8m | m+2 |

Every target exponent is positive. The different numbers of source
and target letters at the internal G boundary are retained by (1);
each complete macro in the table has exactly equal totals.

## Complete cyclic parsing

Pair each J with the Q immediately following it. The pairs are
disjoint, since a Q is not a J. If every block belongs to a pair,
the cyclic coding is (JQ)^m. Replace it by R^m, using G in (1).
This saves m exits and has exactly the same totals.

Otherwise call each unpaired block an anchor. Every anchor is P or Q.
Starting at any anchor, take that anchor together with all successive
JQ pairs up to the next anchor. These intervals partition the entire
cyclic coding. An interval with no pair is a single P or Q; every
other interval is B(JQ)^m. There is no overlapping-window assumption,
including when just one anchor consumes all pairs across the cyclic
cut. Apply the table to this partition.

At least one exit is saved. If there is a J, some cluster saves at
least one; if there is no J, the assumed Q supplies a saving. All
other macros have nonnegative saving. The same conclusion holds in
the entirely alternating case.

## The target is an ordinary cycle

Write t for the complete target and Delta=D(w)=D(t)>0. Composition
of the macro identities gives

    N(t)=(9N(w)-11Delta)/8,

or N(t)=(2N(w)-5Delta)/3 in the entirely alternating case. Since
Delta is coprime to six, Delta divides the integer N(t) whenever
Delta divides N(w). Thus y=N(t)/Delta is a positive odd integer.

This also gives every original target vertex, not just its first
one. If t_i is a cyclic rotation of t, then

    2^(t_i[0]) N(t_(i+1)) = 3N(t_i)+Delta.

Induction and coprimality with two give Delta dividing each N(t_i).
All these numerators are positive and odd, so every vertex is a
positive odd integer and every target exponent is its exact
valuation. The identities therefore assemble a literal closed
ordinary target, not merely a rational fixed point or an open path.

The target has fewer presented exits than the primitive source. If
its presentation repeats, its primitive root has at most that many
exits. It is nontrivial: every source block has exponent sum less
than twice its length, hence A<2K, whereas a presentation of the
ordinary fixed odd state one has A=2K.

## Controls and scope

The affine formulas use multiplier three. With multiplier five, even
the P row with H fails: its proposed numerator is 125/4, whereas
the word (2,1) has numerator nine. The positive 5x+1 cycles through
13 and 17 remain outside the source coding and are replayed literally.

Sign reversal transports affine identities by changing the sign of
the translation. The positive 3x-1 cycle through five has the word P
and no Q, so no saving is asserted. The cycle through seventeen has
an exponent four and no such coding. Their literal cycles are
retained. A sign-specific exclusion of all least-exit countercycles
would still require a base case and coverage of every remaining
ordinary 3x+1 source; this restricted descent supplies neither.

No normalized order, height-independent coalescence or open-path
termination is used. Nested returns, normalized aliases and arbitrary
finite ordinary continuations therefore remain compatible with the
construction.
