---
name: theory/models_computation/L494_cf_spectral_family/_proof
desc: |
  Proof of L494: exact CF digit extraction by integer power
  comparisons (Lemma A), compression domination of truncated block
  products (Lemma B), the weighted-operator-norm identity that makes
  the all-heights envelope R(p,q) exactly rational (Lemma C), and
  Sturm isolation plus Perron-Frobenius primitivity for the simple
  dominant root (Lemma D); slope-only dependence by inspection.
tags: []
sources: []
created: 2026-07-23T17:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L494_cf_spectral_family/_proof

[[theory/models_computation/L494_cf_spectral_family/_index|..]]

***

Notation as in the statement: theta' = log_m 2, Beatty block
w(p/q), truncated step matrices M_0^(E), M_1^(E) on excess states
{0..E}, block product Q(p/q, E) with w_1 applied first, and
R(p,q) = q^q / (p^p (q-p)^(q-p)).

## Lemma A (exact continued fraction)

The digit loop maintains the state x = log_B A with A, B rational
greater than 1, stored as exact rationals. The current digit is the
largest f >= 0 with B^f <= A, decided by cross-multiplied integer
comparisons, and the update (A, B) <- (B, A / B^f) is exact on
rationals. Termination per digit: B > 1 makes the power comparison
terminate, and A / B^f in (1, B] restores the invariant. Equality
B^f = A never occurs at these arguments: it would force an identity
2^a = m^n with m odd, impossible by parity. The convergents follow
by the standard recurrence p_n = a_n p_(n-1) + p_(n-2),
q_n = a_n q_(n-1) + q_(n-2). The independent re-characterization in
(i) is the classical theorem that the best rational approximations
of the second kind of an irrational are exactly its convergents;
theta' is irrational by the same parity fact, and the machine sweep
checks the equivalence exhaustively over the listed denominator
range in exact arithmetic (the absolute linear form
|q' theta' - p'| is compared via the rational representative
max(A, 1/A) for A = 2^(q') / m^(p'), using that log_m is
increasing).

## Lemma B (compression domination)

Let P_E be the orthogonal projection onto excess states {0..E}. For
nonnegative matrices X, Y, entrywise
P_E (X Y) P_E >= (P_E X P_E)(P_E Y P_E): expanding the left side
sums over all intermediate states, the right side only over
intermediate states <= E, and every summand is nonnegative.
Iterating over the block letters,
P_E Q(p/q, E') P_E >= Q(p/q, E) entrywise for every E' >= E (each
truncated factor M_(w_i)^(E) equals P_E M_(w_i)^(E') P_E restricted
to {0..E}). Two standard Perron-Frobenius facts finish:
entrywise domination of nonnegative matrices gives
rho(Q(p/q, E)) <= rho(P_E Q(p/q, E') P_E), and the spectral radius
of a principal submatrix of a nonnegative matrix is at most that of
the full matrix, so rho(P_E Q(p/q, E') P_E) <= rho(Q(p/q, E')).
With Lemma D identifying r_E = rho(Q(p/q, E)), this is the left
half of (iii).

## Lemma C (rational envelope)

Fix a rational weight c > 0 and set w(e) = c^(-e). The weighted-l1
operator norm of a nonnegative matrix M is the maximum over source
states e of sum_d M_(d,e) w(d) / w(e). For M_0^(E) the destinations
of e are e and e + 1 (the second dropped at e = E), so every column
sum is at most 1 + 1/c; for M_1^(E) the destinations are e - 1 and
e (the first dying at e = 0), so every column sum is at most 1 + c.
Submultiplicativity over the block, which has q - p zeros and p
ones, gives for EVERY height E':
rho(Q(p/q, E')) <= ||Q(p/q, E')||_w <= (1 + 1/c)^(q-p) (1 + c)^p.
At the rational choice c = (q - p)/p the right side is exactly
(q/(q-p))^(q-p) (q/p)^p = q^q / (p^p (q-p)^(q-p)) = R(p,q). This is
the right half of (iii): the all-heights quantifier is carried by
the norm mechanism, uniformly in the truncation, not by finite
verification. The machine leg re-verifies the algebraic identity at
c = (q - p)/p in exact rational arithmetic per convergent.

## Lemma D (isolation and dominance)

Sturm's theorem counts the distinct real roots of chi in an
interval (lo, hi] as the difference of sign variations of the Sturm
chain of the squarefree part of chi at the endpoints. The bisection
scheme starts from an upper bound that dominates every positive
real root (1 plus the maximum row sum of Q dominates rho(Q), and
no real eigenvalue of a nonnegative matrix exceeds rho), keeps the
topmost root, and refines until the count on (lo, hi] is exactly 1
with no roots above hi; the endpoints are dyadic rationals. The
mechanical certificate Q(p/q, E)^t > 0 entrywise makes Q primitive,
so by Perron-Frobenius the spectral radius is a simple positive
eigenvalue strictly dominant in modulus; being real and dominant it
is the largest real root, hence the isolated r_E, and (ii) follows:
r_E is an algebraic integer of degree at most E + 1 with the
explicit annihilating monic integer polynomial chi and the explicit
isolating interval. (The minimal polynomial is the unique
irreducible factor of chi with a root in [lo, hi]; the
factorization is deliberately not performed -- see the doors.)

## Slope-only dependence (iv)

By inspection the step matrices contain no m and no b: b-blindness
of the underlying counts is L48, and the entries of M_0, M_1 are
the fixed 0/1 flow patterns of the excess ladder of L47. The block
w(p/q) is a function of the slope alone, hence so are Q(p/q, E),
chi, and R(p,q). m enters the family exclusively through which
slopes arise as convergents of log_m 2; the shared convergent 1/2
of m = 3 and m = 5 carries identical characteristic polynomials
(machine-checked at both heights). QED.
