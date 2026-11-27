---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/terminal_phases
title: Literal terminal phases and same-row exit lifts
desc: |
  Balanced terminal phases, full gcd, empty direct-family panels and exact original-price comparisons on actual later anchors.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Literal terminal phases and same-row exit lifts

***

**Standing.** Author-recorded arguments and finite exact checks, without independent review or Lean verification. The sourcewise L528 supplier remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|The evidence page states the computational scope]].

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted prefix model]]; all prices refer to the original coefficients.

## Literal clearing and balanced terminal phases

Use the ordinary shortcut map T(n)=(3n+1)/2 on odd n and n/2 on even n.
For an odd positive source n set h=(n-1)/2. At clock t put N=t+1,
X=T^N(n), Y=T^t(h), and let s,r count odd steps on those two prefixes.
Retain a=s-r>0 and the positive rational center Y-X/3^a. Apply the
rational shortcut literally, using the numerator parity after writing the
center with odd denominator, until it becomes an integer M. Let k be
this clearing length. The finite test checks that its word has exactly a
odd steps. It constructs an actual terminal path from M to 1, of length
r_M and odd-step count b_M; an unresolved path fails the test. Define

    tau(M)=r_M-2b_M, kappa=k+tau(M).

Appending copies of the actual 1,2,1 cycle equalizes terminal odd counts
without changing tau. No universal terminal-completion premise is used.
Write the original prefix identity 2^N X=3^s n+C_i. For clocks i<j set

    d=(t_j+kappa_j)-(t_i+kappa_i), d_plus=max(d,0), d_minus=max(-d,0),
    O=s_j-s_i, C_j=3^O C_i+2^N_i C,
    Delta=2^(d_plus) - 2^(d_minus) * 3^O,
    A=3^s_i Delta, B=Delta C_i-2^(N_i+d_minus) C.

The exact same-source evaluation and full gcd are

    A n+B=2^(N_i+d_plus) X_i-2^(N_j+d_minus) X_j,
    g=3^rho gcd(Delta,2^(N_i+d_minus) C),
    rho=min(s_i,v3(B)), gamma=oddpart(gcd(Delta,C)).

For the retained pairs O>0 and the displayed evaluation is checked
nonzero. Since s_i>0 for these pairs, C_i is a three-adic unit; Delta is also a
three-adic unit when O>0. A prime-by-prime comparison proves the gcd identity: away from three,
remove 3^s_i and reduce B modulo Delta; at three the exponent is rho.
The odd part of g is 3^rho gamma. Its dyadic part is also removed before
computing the primitive precision. The n=27 clocks 10,14 pair gives
primitive (1215,-37), precision 15 and quality 8192/313.

A shallow full-pd pair means both original endpoints N_i,N_j are pd with
depth at most three, using depth v2(T^N(n)+1). The original-floor filter
requires every original state through each endpoint to be at least n.
Finite inputs have certified terminal cycles, so the pd test covers the
infinite continuation. These are filters on the stated finite examples.

## Actual-family comparison and complete paid lifts

The direct ECCE C^K sources have an EMPTY positive-center panel for a
structural reason. They satisfy z=6 modulo8, hence n=z-1=5 modulo8.
For h=(n-1)/2,

    T^3(n)=(3n+1)/8=T^2(h),

with one odd step on each prefix. The preceding paired centers are
-2/3 and -1/3; afterwards states and odd counts agree forever.
This covers the whole direct-source family, not an ECCE anchor reached
through an arbitrary original prefix.

A comparison with nonempty panels uses original sources 11,17,4591,6811
and locating their actual later family anchors. The first two have
three balanced pairs each but none with enough precision for the later
anchor lift. The others give:

| Original n | Shifted anchor y | T | K,w | Balanced pairs | Shallow full-pd pairs with original floor | Paid eligible lifts in that class |
|---:|---:|---:|---|---:|---:|---:|
| 4591 | 483726 | 44 | 5,8504 | 5170 | 373 | 166 |
| 6811 | 21006 | 38 | 3,1478 | 1595 | 170 | 15 |

Every clearing word and terminal path to1 was constructed literally.
The full original prefix, balanced appended odd counts, phase lengths
and adjusted kappas are retained. The complete terminal-row gcd is checked,
not replaced by a suffix count. Full pd uses the certified eventual
cycle. The totals are 6771 nonzero balanced pairs and 5144 eligible paid
lifts; these overlapping pairs are algebra checks, not independent samples.

For a primitive terminal pair A*n+B, shifting to z=n+1 gives (A,B-A).
Gcd and valuation are unchanged, but l1 height changes: BOTH Q_n and Q_z
are recorded. No coordinate translation is called a gain. A lift here
requires A odd and primitive precision at least T+k. With

    m=9a_T, C=9E_T+2^(T+1), D=2^(T+k),
    lambda=m/gcd(m,A), u=lambda A/m,
    v=lambda*(A*z+B-A)/D-(w-1)u,

the original vector (B3)-(B5) pulls back to lambda(A,B-A).
Every one of the 5144 lifts has full gcd lambda and unchanged primitive
Q in each chart. Its original coefficient price is charged separately;
it is not the two-prefix price or an uncharged terminal length.

Two decisive same-row comparisons:

- n=4591, clocks 47,62, landings 1,1, kappas 29,27:
  primitive original pair
  (2225477246811061041,2330176725510356033), precision 65,
  rho=2,gamma=5. The y=483726 lift has scalar 9 and original price 900963.
  Its unchanged Q_n is 18446744073709551616/2277826986160708537.
  This is the best shallow-pd, original-floor pair in that finite panel;
  balanced phases do not improve its best quality.
- n=6811: the best shallow-pd, original-floor pair at clocks 30,35
  has precision 42 and is NOT liftable at the chosen anchor, whose
  minimum is T+k=45. Odd scalar cannot fix that precision mismatch.
  The best eligible pair uses clocks 32,41, landings 3,1, kappas 11,17.
  Its original primitive pair is (37802554214175,111591309593147),
  precision 45, rho=3,gamma=1, scalar 6561 and original lift price 658953.
  The unchanged Q_n is 17592186044416/74696931903661.

The finite test includes the empty comparisons.
It supplies no unbounded same-row rate and does not exclude one under
DIV+H2. No common padding is counted as new content. The multirow vanishing issue is respected; each retained pair's evaluation
is checked nonzero. No general completion premise is imported.
