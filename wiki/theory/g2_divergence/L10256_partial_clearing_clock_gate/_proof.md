---
name: theory/g2_divergence/L10256_partial_clearing_clock_gate/_proof
title: Proof of L10256
desc: |
  Clock compatibility and the finite left-bank horizon with all hypotheses and limitations.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10256

***

**Verification.** Complete author argument. The executable checks test the
finite witnesses and algebraic interfaces; they confer no independent standing.


## Literal rows and their original cancellation

Let T be the shortcut map, X_N=T^N(n), and F_N=(3^s_N,C_N), so
F_N(n)=2^N X_N. At cut N choose an offset b in {1,...,N}. At donor
time N-b the cycle beginning at 1 is at Y in {1,2} and has r odd steps.
Put a=s_N-r>0 and require the rational center Y-X_N/3^a to be positive
and reduced with denominator 3^a. Run its shortcut trajectory literally.
After each odd step, remove all following even steps while its denominator
is nontrivial. At remaining denominator 3^q, q>0, write its state p/3^q,
where p is odd and prime to 3, and let k be the actual number of steps.
The first integer has q=0 and clock k(0); no terminal cycle is presumed.

If C_w is the deposit of the clearing prefix, direct substitution gives

    2^k p = 3^a Y-X_N+3^q C_w.

At two cuts define W_i=2^(N_i+k_i)p_i and W_j=2^(N_j+k_j)p_j.
The integer coefficient row R=W_j F_i-W_i F_j has forced conductor
3^q in both coordinates. The leading coordinate contains it since
s_l>=a_l>=q. For the constant coordinate, the terminal identity and
the original prefix give W_l=-C_l modulo 3^q: every other term in
W_l=2^N_l(3^a_l Y_l+3^q C_w,l)-3^s_l n-C_l is divisible by
3^q. Hence W_j C_i-W_i C_j=0 modulo 3^q. Its value is

    R(n)=2^(N_i+N_j)(2^k_j p_j X_i-2^k_i p_i X_j).

The statements concern this row when R(n)!=0, after division by its
entire coefficient gcd. Removing the odd forced conductor alone does not
change the binary analysis below.

## The clock gate

Set v_i=v2(X_i), alpha=p_i/g and beta=p_j/g, g=gcd(p_i,p_j).
Because an odd original step occurs between the cuts, N_i+v_i<N_j.
Every coefficient of R has binary order at least
min(N_i+k_i,N_j+k_j). If k_j+v_i != k_i, the binary order of the
parenthesized difference is min(k_j+v_i,k_i). Therefore

    nu <= N_i+N_j+min(k_j+v_i,k_i)
                         -min(N_i+k_i,N_j+k_j) <= N_j.

For the last inequality, when the second minimum is N_i+k_i, use
min(k_j+v_i,k_i)<=k_i. Otherwise use
N_i+min(k_j+v_i,k_i)<=N_i+k_j+v_i<N_j+k_j.

If k_i=k_j+v_i, the leading summands have unequal binary orders:
N_i+k_i<N_j+k_j. Thus the coefficient gcd has binary order exactly
N_i+k_i. The leading coefficient after complete division is odd, and

    nu=N_j+v2(beta X_i/2^v_i-alpha X_j).

The last argument of v2 is nonzero precisely under the stated nonzero
evaluation assumption. All remaining gcd factors are odd and do not change nu.

Every genuine unweighted row at anchor N_j has odd leading coefficient
at each output, since all prefix leading coefficients are odd. Its first
output evaluates to a multiple of 2^(N_j+1), and its entire coefficient
gcd is odd. Thus its nonzero primitive precision exceeds N_j. The gate
is necessary for any such right-anchor first-failure representation.
The L4915 paid images used in the finite tests have the stronger floors
N_j+e for K=1 and N_j+e+K for its K>=2 construction, with e>=1.
A match alone may still miss the corresponding floor. No complete-image
claim from L4915 is needed for the binary gate itself.

## Finite lookahead

Exactly a_j-q odd clearing steps precede the right partial row, hence
k_j(q)>=a_j-q. Exactly q further odd steps are needed from the left row
to its first integer, so k_i(q)+q<=k_i(0). A match implies

    a_j <= q+k_j(q)=q+k_i(q)-v_i <= k_i(0)-v_i.

For a fixed finite left bank this upper bound has a finite maximum K.
If the original tends to infinity, choose an eventual lower bound H>1 for
all its states. Beyond the starting point, an odd step multiplies a state
by at most (3+1/H)/2 and an even step by 1/2. Since endpoint states stay
at least H, this gives

    s_N >= log(2)/log(3+1/H) * N-O(1).

The coefficient is greater than 1/2. Every allowed cycle donor has at most
ceil((N-1)/2) odd steps, uniformly in its offset. Thus a_N tends to infinity
uniformly over the allowed right donors, proving eventual emptiness of this
fixed-bank right-anchor construction. In the binary language s_(7j)=5j,
so a_j>=5j-ceil((7j-1)/2)=ceil(3j/2).

This is a conditional obstruction to keeping a finite left bank. It is
not a counterexample to a DIV-conditioned exclusion argument. Earlier
eligible anchors and banks whose left cuts also move remain available.

## Controls and integrality

The clock calculation uses exact integer prefixes and actual rational
clearing clocks on one source. Its binary part also holds with multiplier 5;
the evidence checks the native cycle through n=13 in the coordinate
z=3n+1, without claiming to exclude it. The zero evaluation is expressly
removed, including the signed vanishing direction 9Z at z=0.
