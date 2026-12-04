---
name: theory/g2_divergence/L4974_p5_bilateral_type_transfer/_proof
title: "Bilateral full-type lattice-path transfer - proof"
desc: |
  Every word order is summed by an exact two-dimensional character recurrence, paired with its literal past or future window.
tags: []
sources: []
created: 2026-10-27T22:10:00Z
updated: 2026-10-27T22:10:00Z
---

# Bilateral full-type lattice-path transfer - proof

***

This proves [[theory/g2_divergence/L4974_p5_bilateral_type_transfer/_index|L4974 at its stated scope]].

Use the complete ordinary sets and canonical ownership of L4969 and
the common-core starred restriction of L4971. All finite Fourier sums below
are exact identities, with chi_xi(v)=exp(2 pi i xi v/M).

## Full-order lattice paths

Fix full counts A,B, J=3A+4B, K=2A+3B. At a backward prefix with counts a,b put

```text
J_(a,b)=3a+4b,       K_(a,b)=2a+3b,
c_(a,b)=2^(J-J_(a,b)-1) * 3^(K_(a,b)).
```

For a full word w,

```text
C_w = sum_(proper backward prefixes (a,b) of w) c_(a,b).   (LP)
```

Indeed the carry recursion is C_new=2^(d+1)C+2^d3^K, so

```text
C_new/2^J_new = C/2^J + (1/2)3^K/2^J.
```

The increment is independent of which of the two letters is taken from that prefix. Multiplying by the fixed final 2^J proves (LP).

For M=2^(J+4) and a frequency xi, let

```text
w_xi(a,b)=chi_xi(-3^(-K)c_(a,b)).
```

The sum Z over every remaining ordering satisfies

```text
Z(a,b)=w_xi(a,b)[Z(a+1,b)+Z(a,b+1)],             (DP)
```

omitting a child once its count is exhausted and setting Z(A,B)=1 when
there is no frozen terminal. A frozen last letter is implemented by stopping
the free lattice path one letter short and including that last increment in
its boundary value. A prescribed prefix contributes its exact phase
chi_xi(-2^(J-J_pi)C_pi3^(-K)). Restricting the first remaining edge supplies
the separate next-depth-two and next-depth-three sums G_(pi,tau,d)(xi).

For a given type and character this uses at most (A+1)(B+1) states. It retains the unbounded cost and frequency data; it is not a bounded exact carry automaton. It also does not give a polynomial-time ordinary count: the interval-weighted Fourier sum below still has exponentially many possible frequencies.

For the past type tau=(A,B,last), define the periodic window

```text
H_tau(y)=1_[I^*_(b,J,K) intersect {y>=4}](y)
         *1_[last!=2 or 3 does not divide y],
```

periodized modulo M, and Hhat_tau(xi)=sum_y H_tau(y)chi_xi(-y), summing over
one period. Its original positive support has width less than M and lies
below M: the upper real endpoint is less than 2^J since 3^K>2X.
Thus periodization does not merge two oldest integers. Finite character
orthogonality gives the **exact** complete weight

```text
W_(tau,pi,r,d)
  = (1/M) sum_(xi mod M) Hhat_tau(xi)
      chi_xi(2^J r 3^(-K)) G_(pi,tau,d)(xi).     (WT)
```

The allowed total costs obey K-last<K_b<=K. At these fixed costs, freezing the terminal letter retains exactly the original first crossing. The common window, positivity, current residue and canonical terminal guard all remain in (WT). Its output is a count of ordinary integers.

## The future coefficients

Reverse a complete future word and call its backward carry E, total cost L and odd count O. It satisfies

```text
2^L u=3^O a+E.
```

For a prescribed terminal current residue eta in {4,8,12}, its initial integer has exactly the phase

```text
a=(2^L eta-E)3^(-O) mod 2^(L+4).                (FP)
```

The interval is the original interior future interval, unchanged. To obtain A_b(r,rho;s), put the additional exact restrictions a=r mod16 and a=rho mod3^s in this interval window. The same finite Fourier identity and lattice-path transfer then sum every future word of the type. If d is the first letter of the reversed word, its first-crossing guard is L-(d+1)<L_b<=L. All terminal residues, types and allowed first letters are summed. There is no past terminal-twin subtraction in this future formula.

Proof of the literal interpretation: the congruence implies the reversed complete forward itinerary, by the oldest congruence induction of L4971. Positivity and the terminal residue are explicit. A literal initial integer determines its unique first-crossing future word, so the sum has no word multiplicity. Selected rho remains the actual phase coming from the complete past prefix; it is not averaged or shifted.

## Paired-word factorization

Fix a prefix, full counts and a frozen terminal letter. Pair some disjoint adjacent tail positions, allowing either 23 or 32 at each selected pair. Other letters remain fixed. All choices have the same total J,K and the same oldest interval and terminal mask. If the pair starts after prefix cost (J_i,K_i) and has suffix cost (j_i,k_i), replacing 23 by 32 changes the full ternary deposit by

```text
gamma_i = 36 * 2^(j_i) * 3^(K_i).
```

For the general qx+sign calculation this is

```text
gamma_i = 4q^2(q-2) * 2^(j_i) * q^(K_i).
```

The changes add independently because the paired alternatives have identical linear multipliers. With M=2^(J+4), write

```text
beta_r = (2^J r-sign*C_0)q^(-K) mod M,
delta_i = -sign*gamma_i*q^(-K) mod M.
```

The complete packet phase is beta_r+sum_i epsilon_i delta_i. Its ordinary contribution is obtained by applying the actual common interval and canonical terminal mask to this phase; no individual exchange is asserted to preserve an ordinary lift.

Let chi_xi(v)=exp(2*pi*i*xi*v/M). When the first free pair is immediately after the prefix, give next-depth two sign + and three sign -. The current-row/next-depth mixed Fourier polynomial is exactly

```text
(chi_xi(beta_8)-chi_xi(beta_12))
  * (1-chi_xi(delta_0))
  * product_(i>0)(1+chi_xi(delta_i)).              (PF)
```

Distinct pair positions have distinct v2(delta_i)=j_i+2. Consequently no two subset choices have the same phase, and the current-row shift, whose valuation is J+2, does not identify two of these phases either. This is a formal phase injectivity statement; it is not a replacement of ordinary occupancy by word multiplicity.

The packet identity is an identity of signed integer coefficient measures on
Z/MZ. Multiplying it by the Fourier transform of the actual window gives its
ordinary contribution. The distinct valuations prove phase injectivity by
looking at the least valuation in a nonzero difference of two subset sums;
the row shift has higher valuation than every such difference.

For either sign and odd q, replace3 by q and multiply carry phases by the
sign. Controls also keep their ordinary lattice: for5x+1 use z=1 modulo3.
The signed fixed anchor4 survives; its relevant future rows are4,8, so the
positive ternary row exclusion must not be reused. No averaging of the
selected ternary phase is made in either Fourier identity.


**Verification record.** The argument is author-recorded; the shared finite evidence checks the declared instances. No independent assessment is claimed.
