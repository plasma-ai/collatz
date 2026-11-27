---
name: theory/g2_divergence/L4880_completed_signed_quiet_returns/_proof
title: "Completed signed quiet returns: proof"
desc: "Finite prefix cancellation, ordinary completion, total mass and a convex combination of actual signed return centers."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-10-28T01:00:00Z
---

# Completed signed quiet returns: proof

***

Use the notation of the statement. Write eZ,eU for the numbers of
even tau steps on Z,U, so a=1+eZ-eU. Define

    S_t(z)=sum_(j<t,tau^j(z) odd) 2^j/3^e_j(z).

Induction on tau gives tau^t(z)=(3^e_t/2^t)(z+S_t(z)). Since
Z_0=3M and U_0=M, the original coefficient cancels exactly:

    c_t=q_t G_t(S_t(3M)-3S_t(M)).                    (1)

This finite identity holds for every ordinary pair and also for formal
paired words following the same carry recurrence. It does not permit
changing a selected original's parity word.

## Ordinary completions

A divergent positive ordinary orbit has no repeated state: a repetition
would give an eventual finite cycle. L6000 bounds all finite reciprocal
partial sums uniformly, hence sum_j 1/T^j(x) is finite. The exact product

    T^t(x)/(3^s_x(t)/2^t)
      =x product_(j<t,T^j(x) odd)(1+1/(3T^j(x)))

therefore tends to a finite positive limit. Divergence implies that the
homogeneous multiplier tends to infinity. Adding one in the numerator
does not change the limit, which is Lambda(x). Consequently the
nondecreasing partial sums S_t(x+1) converge and F(x+1)=Lambda(x)-(x+1).
The shift identity is Lambda(T^r x)=(3^s_x(r)/2^r)Lambda(x).

The omitted tail after t in S_t(z) is (2^t/3^e_t)F(tau^t z).
Subtract the two full sums in (1) to obtain

    c_t/q_t=G_t Delta+3^a_t F(U_t)-F(Z_t),
    Delta=F(3M)-3F(M)=(3/2)(Lambda(n)-2Lambda(h)).    (2)

Equation (1) also gives c_t/(q_t G_t)->Delta. Thus bounded carry on
any cofinal clock set forces Delta=0, even without bounded lag, since
q_t>=1. If Delta!=0, c has its sign eventually and
|c_t| is asymptotic to |Delta|q_t G_t. This rules out bounded absolute
carry for that pair, not all valuation or arithmetic operations.

## Total mass

For a tail put W_j=2^j/3^e_j, A_N=sum_(j<N)W_j and
F_N=sum_(j<N,tau^j(z) odd)W_j. The increments of W are -W_j/3
at an expanding tau step and W_j at a contracting step. Therefore

    A_N=3+4F_N-3W_N.

For a divergent ordinary tail, F_N converges and W_N->0, proving
Fstar(z)=sum_(j>=0)W_j=3+4F(z). Finiteness is not a uniform bound
at cofinal cuts. If |a|<=K on a whole tail and Delta=0, then
eU(t,t+u)>=eZ(t,t+u)-2K, whence

    |c_t| <= (3^(3K)+3^K) Fstar(Z_t).                (3)

Thus cofinally bounded absolute mass at actual quiet cuts is sufficient
for the existing quiet-carry consumer. No converse follows from (3).
An all-tail mass bound gives an all-tail bound on nonzero v2(c_t),
so L4873 then transfers H2 without the Subspace Theorem premise.

## Choosing actual quiet returns

Now assume the bounded-lag divergent H2 branch. L4873 makes h divergent.
By L4506, D_n(t+1)<=W at cofinally many actual clocks, for some finite W.
There are finitely many possible lag labels there, so one A occurs
cofinally. Since G_t->infinity, after any such cut there is another
with G at least twice as large. Choose cofinal t_i with that property.
Their actual blocks have equal weights on the two tracks because the
endpoint lag is A. Their elapsed lengths need not be bounded.

Let c_i=c_(t_i), q=3^max(-A,0). L4882 supplies

    c_(i+1)=lambda_i c_i+(1-lambda_i)theta_i,
    lambda_i=G_(t_(i+1))/G_(t_i)>=2.

Write H_(i,j)=G_(t_j)/G_(t_i). Direct telescoping gives

    c_i=c_m/H_(i,m)
       +sum_(j=i)^(m-1) theta_j
          (1/H_(i,j)-1/H_(i,j+1)).                  (4)

The weights are positive and sum to 1-1/H_(i,m). If |theta_j|<=B,
the sum converges absolutely and its limiting weights sum to one.
By (2), c_m/H_(i,m)->q G_(t_i)Delta. Hence

    c_i=q G_(t_i)Delta
       +sum_(j>=i) theta_j
          (1/H_(i,j)-1/H_(i,j+1)).                  (5)

Under the separate premise Delta=0, c_i belongs to the closed convex
hull of the future centers, so |c_i|<=B. Conversely, if |c_i|<=B
at all selected cuts, then

    |theta_i|=|lambda_i c_i-c_(i+1)|/(lambda_i-1)<=3B.

Allowing a thinning of quiet cuts, this is an equivalent reformulation
of the signed bounded-carry supplier, conditional on Delta=0. A bound
for a particular first-available doubling selector is a stronger
sufficient proposal, not a consequence of bounded carry on some other
subsequence.

Conditional on L4864's exact premise, L4878 turns the obtained bounded
carry and complete input depth at these same cuts into H2 of h.
Bounded lag already gives divergence, and the original inequality
0<h<n is paid before any later window. A least divergent H2 n
therefore cannot meet these two additional supplier hypotheses.

## Scope and controls

The use of L6000 is specific to distinct positive ordinary states.
Neither a 2-adic source nor a freely prescribed real history acquires
that premise. The selector and signed sum do not replace the original
source, do not align unrelated finite-liminf subsequences, and do not
assume exponential growth. Equations (4)--(5) retain the whole selected
interval rather than asserting a bounded delay to a growth ladder.

The affine-center algebra also works for other odd multipliers. On
3x-1, the positive cycle 5,7,10 has return map (9x-5)/8 with center
five, consistent with the algebra. Positive integer projections for
5x+1 likewise survive. No quinary convergence follows: the stated
ordinary premises and the ternary complete-depth consumer are not
available merely from this algebra.
