---
name: theory/g1_tower/L3198_automatic_theta_independence/_proof
desc: A finite alphabet converts any rational linear shift identity into eventual periodicity.
tags: []
sources: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:50:00Z
---

# theory/g1_tower/L3198_automatic_theta_independence/_proof

***

Let 0<r<1 and x be nonzero rational numbers, let h be a positive integer,
and set R=r^h. Let epsilon_n belong to a finite subset of Q and not be
eventually periodic. For a fixed s>=0 put

    T(z) = sum_(n>=0) R^(n(n+1)/2) x^n z^n,
    F_s(z) = sum_(n>=0) epsilon_(s+n) R^(n(n+1)/2) x^n z^n.

There is no identity

    sum_i a_i(z) F_s(r^i z) + sum_i b_i(z) T(r^i z) = C(z)       (1)

with rational functions a_i,b_i,C in Q(z), finite sets of integer shifts i,
and at least one nonzero a_i. All functions may be read as formal series.

Proof. Clear the rational-function denominators, so all coefficients and C
are polynomials. Write a_i(z)=sum_j a_(i,j) z^j, and similarly for b_i.
For n larger than all polynomial degrees, divide the coefficient of z^n
in (1) by the nonzero R^(n(n+1)/2)x^n. With t=r^n, the result is

    sum_j A_j(t) epsilon_(s+n-j) + D(t) = 0,

where D is a Laurent polynomial and

    A_j(t) = x^(-j) R^(j(j-1)/2) sum_i a_(i,j) r^(-ij) t^(i-hj).

If some a_(i,j) is nonzero, some A_j is nonzero: at fixed j the powers
i-hj are distinct. There are only finitely many vectors
(epsilon_(s+n),...,epsilon_(s+n-J)). For each vector which occurs
infinitely often, the resulting Laurent polynomial in t vanishes at
infinitely many distinct r^n. It is therefore identically zero. Every vector
which occurs only finitely often disappears after one common cutoff.

Choose a Laurent coefficient for which the coefficient of at least one
epsilon_(s+n-j) is nonzero. For every sufficiently large n this gives a
nontrivial affine recurrence with constant rational coefficients,

    sum_j c_j epsilon_(s+n-j) = c.

Let j_0 and j_1 be the smallest and largest indices with nonzero c_j.
The recurrence determines epsilon_(s+n-j_0) from the previous j_1-j_0
values. Since these values range over a finite set, the finite state evolves
deterministically and is eventually periodic. This contradicts the
hypothesis on epsilon. Thus (1) is impossible. QED.

Also, the h ordinary functions T(r^i z), 0<=i<h, are linearly independent
over Q(z) modulo Q(z). Indeed, after the same coefficient calculation the
powers i-hj are pairwise distinct. A relation with rational right side
forces every polynomial coefficient to vanish.

Consequently any finite collection of distinct shifts of F_s, any subset
of these h ordinary functions, and the function 1 are jointly linearly
independent over Q(z).

This last assertion allows arbitrary distinct integer shifts of F_s; their
indices need not lie in a complete residue system modulo h. It is stronger
than a finite numerical rank test, but it concerns functional identities.

For Thue--Morse, epsilon_n=(-1)^popcount(n) is not eventually periodic.
Here is the elementary check needed by the lemma. An eventual even period
2p gives the eventual period p by epsilon_(2n)=epsilon_n, so an eventual
period would give an odd one, 2k+1. Applying that period to 2n and 2n+1 gives

    epsilon_(n+k) = -epsilon_n,
    epsilon_(n+k+1) = -epsilon_n

for large n. The sequence would be eventually constant, contradicting
epsilon_(2n+1)=-epsilon_(2n). The same conclusion holds for every shifted
tail epsilon_(s+n).
