---
name: theory/models_computation/L9493_expanding_register_obstruction/_proof
title: "Expanding sequential, positive and diagonal readouts cannot pay the unit edges - proof"
desc: "Regular sublevels and common logarithmic growth exclude three nonlinear rank classes while leaving general nonnegative matrices open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:31:36Z
---

# Expanding sequential, positive and diagonal readouts cannot pay the unit edges - proof

Standing: author argument. All inputs are full canonical low-digit-first
base-six numerals. The desired payment is

    h(n)-h(Tn) >= n mod 2,       n>1, 3 not dividing n.       (P)

Three classes are considered separately. The first is a deterministic finite
state readout with registers x=0,p=1 and digit updates

    x' = x+p w(q,d),   p' = lambda(q,d) p,
    q' = delta(q,d),   h = x+p tau(q) at the end,             (E)

where all weights are fixed nonnegative reals and all multipliers are
fixed reals strictly greater than one. Finiteness gives uniform constants
1<lambda_min<=lambda(q,d)<=lambda_max. The second class has a strictly
positive integer matrix M_d for every digit, nonzero nonnegative integer
vectors o,v, and h(n)=o M_(last)...M_(first) v. General nonnegative matrices
with zero entries are outside the second class. The third class consists
of diagonal nonnegative integer digit matrices, again with nonnegative
integer initial and output vectors. It includes independent multiplicative
registers with positive sums at the output, and allows zero diagonal entries.

## 1. Bounded sublevels force a last charge near the top

For (E), every sublevel h(n)<=B is a regular language. If there is no
positive weight at all, h is zero and fails (P). Otherwise let delta>0 be
the smallest positive transition or terminal weight. A positive charge at
position i contributes at least delta lambda_min^i. Choose N with
delta lambda_min^(N+1)>B. For words longer than N+1, only the first N+1
positions can have positive charges; all later transitions and the terminal
weight must be zero. A finite automaton can enumerate those finitely many
prefixes, retain their state and total charge, and then accept exactly the
zero-cost suffixes with terminal weight zero. Shorter words form a finite
exception. This proves regularity, also for real coefficients.

Under (P), the unit sublevel is contained in H_floor(B): at most floor(B)
odd steps are possible, and then the literal halving tail reaches one.
[[theory/models_computation/L9492_regular_bounded_odd_height/_index|L9492]] proves that every regular base-six subset of this bounded-height
set is finite. Thus h is proper on the units.

Cross the readout with the finite canonical/unit guards. There is a fixed
C such that every sufficiently long accepted word has a positive charge
at a position i>=L-C, where L is its length. To see this, suppose the
zero-cost suffix following the last positive charge were longer than the
number of product states, with terminal weight zero. A repeated state
would let us repeat a zero-cost loop. Every resulting word is canonical
and a unit. Its earlier charges are unchanged, and every later charge
remains zero, so h is unchanged despite the extra multiplier updates.
This produces an infinite sublevel, contrary to properness. The same
argument applies when the whole word has zero cost. A positive terminal
charge already occurs at position L.

Let P_L be the product of the L multipliers along the readout. If w_max
and tau_max are the largest weights, the preceding fact gives constants
c,C'>0, independent of the word, such that for all sufficiently large units

    c P_L <= h(n) <= C' P_L.                                (6)

The lower bound follows from P_L/P_i<=lambda_max^C and a positive charge
of size at least delta P_i. For the upper bound,

    sum_(i<L) P_i <= P_L/(lambda_min-1),

so C'=w_max/(lambda_min-1)+tau_max suffices. In particular

    log h(n) = g(n)+O(1),
    g(n)=sum_(i<L) log lambda(q_i,d_i).                      (7)

Here g is a finite additive readout whose every digit weight is at least
log(lambda_min)>0. The error is uniform over all sufficiently large units.

## 2. Positive additive means cannot have bounded loss on orbit segments

We use the estimates in sections 1--4 of the [proof of L9491](../L9491_mixed_radix_additive_obstruction/_proof.md), with the
following precise weaker premise. For some constant A, suppose

    g(x)-g(T^r x) >= -A                                    (8)

whenever the endpoints are sufficiently large units and the finite segment
does not meet the halt. The constant is independent of the segment length.
Equation (7) and weak monotonicity of h imply (8).

Literal cylinder steering from L9491 connects any two unit-accessible
closed components by one fixed finite block on an AP of ordinary integers.
The uniform block and AP-window estimates give mean g values
mu_C log_6(Y)+o(log Y) on the two endpoint families. The fixed allowance
A disappears after division by log Y. Steering in both directions forces
one common closed mean mu. Because every digit weight is positive and
bounded below, mu>=log(lambda_min)>0.

Now take the actual R-odd-step chain

    n_j=3^(j+1) 2^(R-j) z-1,       0<=j<=R,

with ordinary z uniform in [Y,2Y), Y=6^ceil(R^(5/4)). All sources are
odd units greater than one. The non-coprime AP-window estimate of L9491,
using blocks of length ceil(R^(2/3)), gives

    E[g(n_0)-g(n_R)] = -mu R log_6(3/2)+o(R).               (9)

Since mu>0, this tends to minus infinity, contradicting the uniform lower
bound -A. It is important that (8) concerns the whole segment. A loss
allowance proportional to R would not give this contradiction.

This proves the obstruction for (E), including arbitrary finite state
structure and state-dependent expanding multipliers. If lambda is constant,
there is also a shorter final argument: (6) makes h(n) comparable to
n^(log_6 lambda), whereas the same literal odd chain has an unbounded
endpoint-to-source ratio. The proof through (9) handles variable factors.

## 3. Strictly positive matrix products have one mean logarithmic growth

Let the matrix dimension be d. Put a=min_(digit,i,j) M_digit[i,j]>=1,
b=max_(digit,i,j) M_digit[i,j], and R_0=b/a. Write |A| for the sum of a
matrix's entries, and for a digit word u define

    F(u)=log(|M_u|/d),       M_empty=I, F(empty)=0.

For any nonempty product A, its column sums differ by a factor at most
R_0: its rightmost digit matrix has all entries between a and b, and left
multiplication by a nonnegative row preserves these bounds on ratios.
Consequently, for products A,B,

    |A||B|/(d R_0) <= |AB| <= R_0 |A||B|/d.

The empty-product case satisfies the same inequality. It follows that

    |F(uv)-F(u)-F(v)| <= log R_0.                           (10)

Replacing one letter of a word changes its product entrywise by a factor
between 1/R_0 and R_0, and therefore changes F by at most log R_0.

Let U_l be l independent uniform digits and f_l=E F(U_l). Equation (10)
gives |f_(l+m)-f_l-f_m|<=C_0 with C_0=log R_0. Iterating this inequality
and dividing by the number of blocks proves existence of a limit mu and

    |f_l-mu l|<=C_0.

One can obtain existence directly from subadditivity of f_l+C_0 and
superadditivity of f_l-C_0; their upper and lower limiting bounds differ
by at most 2C_0/l for each l.

Expose the random letters one at a time. The resulting conditional-mean
martingale has differences bounded by C_0, using the single-letter
replacement bound above. Orthogonality of its differences gives variance
at most l C_0^2. Thus

    E |F(U_l)-mu l| <= C_0 sqrt(l)+C_0.                     (11)

All entries are integers. If d>=2, then |M_u|>=d^(l+1), so mu>=log d>0.
If d=1, mu is the average of the six logarithms of the digit entries;
it is positive unless every digit entry is one. That exceptional readout
is constant and cannot satisfy the positive odd margin in (P).

## 4. Correlated AP endpoints contradict that positive growth

The positive matrices also give, uniformly over all nonempty words,

    log h(n) = F(word(n))+O(1).                             (12)

For a product of at least two letters, its leftmost and rightmost digit
matrices make all entries comparable within R_0^2. Nonzero nonnegative
o,v then bound o M_u v above and below by fixed positive multiples of
|M_u|. The finitely many one-letter cases can be included in the constants.

Apply the one-window AP estimates from L9491 to F of each length-l block.
By (11), a uniform block has mean mu l+O(sqrt(l)); its maximum absolute
value is O(l), so a total-variation error epsilon changes the mean by
O(l epsilon). Equation (10) combines the blocks with an error O(number
of blocks). Boundary blocks of total length O(l+log R) contribute that
same order of error, since 0<=F(u)<=length(u) log(db).

For the two endpoint APs of the chain in section 2, use
H=ceil(R^(5/4)), Y=6^H and l=ceil(R^(2/3)). The complete resulting error is

    O(H/sqrt(l)+H/l+l+log R+H R^(-10))=o(R).

The estimates therefore give

    E[F(word(n_0))-F(word(n_R))]
       = -mu R log_6(3/2)+o(R).

Weak monotonicity of h and (12) instead bound each difference below by
one fixed constant. This is impossible when mu>0. Together with the
constant exceptional case, it excludes all strictly positive integer
matrix readouts from (P).

## 5. Diagonal matrices: repair by a maximum of finitely many means

The positive-matrix proof does not simply extend to matrices with zeros.
For A=diag(2,1) and B=diag(1,3),

    |A^k B^k| / (|A^k||B^k|/2)
      = 2(2^k+3^k)/[(2^k+1)(3^k+1)] -> 0.

Thus no fixed constant in (10) works even for this proper sparse readout.
It is not a paying counterexample: with digit parity selecting A or B and
initial/output vectors (1,1), the edge 5 to 8 increases its value from
4 to 5. The failed estimate calls for a different argument.

For diagonal matrices write

    h(n)=sum_j c_j product_i lambda_j(d_i),

where c_j are nonnegative integers. Discard coordinates with c_j=0 and
let J consist of the remaining coordinates for which every lambda_j(d)
is positive. Any word containing all six digits kills every coordinate
outside J. If J is empty, or every entry in J is one, h is constant on
the infinite regular unit language of such words. That contradicts the
properness consequence of L9492 under (P).

Hence J is nonempty and at least one entry in J exceeds one. Put

    g_j(n)=sum_i log lambda_j(d_i),
    mu_j=(1/6) sum_d log lambda_j(d),
    mu=max_(j in J) mu_j > 0.

Each g_j is a one-state nonnegative additive readout. Uniform independent
digit blocks have expected absolute deviation O(sqrt(l)) from mu_j l.
The AP-window block estimates of L9491 then imply, for either endpoint
family of the R-odd-step chain,

    E |g_j(n)-mu_j length_6(n)|=o(R).                       (13)

This uses the triangle inequality over the blocks, not independence of
different AP windows. The same H and l as in section 4 give the bound.

Choose one of the interior length-l windows covered by those estimates.
For uniform digits its probability of omitting some digit is at most
6(5/6)^l. The AP-window error is O(R^(-10)). Except on an event of that
combined probability, the full word therefore contains all six digits,
and

    log h(n)=max_(j in J) g_j(n)+O(1).                      (14)

The positive coefficients c_j affect only the bounded term. Under (P),
properness makes h(n)>0 for every sufficiently large unit, including the
exceptional event. There 0<=log h(n)=O(length_6(n)), since the matrices
have fixed nonnegative integer entries. Its contribution to the average
is o(R). Equations (13),(14) consequently give

    E log h(n)=mu log_6(size of n)+o(R)

on both endpoint APs. Their expected logarithmic drop is again
-mu R log_6(3/2)+o(R), contrary to weak monotonicity. This excludes all
the stated diagonal readouts. It makes no assertion about matrices that
merely admit a diagonalization with signed coefficients.

## 6. Controls, integrality and the remaining gap

The expanding readout h(n)=n (lambda=6, digit weight=d, terminal zero)
does pay every halving edge. In the complete halving carry product,
p(state)=-carry is an exact suffix potential: for a paired digit u,v,

    (u-v)+6 p(next)-p(state)=v>=0.

The carry is zero at a terminal. This is a positive all-input control;
odd payment fails, for example, on 5 to 8. The four native control cycles
defeat every scalar all-edge payment by telescoping, regardless of the
shape of a matrix or cone certificate.

A proper sparse neutral control is h(n)=length_6(n)^2. Its three-register
digit matrix sends (x,y,1) to (x+2y+1,y+1,1), starting at (0,0,1).
The complete halving product has no productive target-only digit. Hence
the correlated cone xs>=xt, ys>=yt>=0 is preserved: paired digits add
2(ys-yt) to the first difference, and a source-only digit adds 2ys+1.
This pays all halving edges, but 5 to 8 has difference -3. It demonstrates
that the properness and sparse-matrix requirements leave nontrivial
readouts; they do not supply odd payment.

The averaged estimates are applied to endpoints of the same literal
positive-integer chain. They are not claims about normality of individual
powers, independent suffixes, or an abstract word path. L9492 uses actual
halting paths only for its bounded-height set and assumes no convergence
for other integers.

These obstructions do not exclude general sparse noncommuting matrices,
neutral multiplier updates, multiple registers with unbounded relative sizes, or nonlinear
comparison relations. A paying nonnegative integer matrix readout would
have to be proper by L9492. Constructing such a readout together with
correlated invariant cones remains open. The conjecture is not decided,
and no necessity or strictly weaker keystone claim is made.
