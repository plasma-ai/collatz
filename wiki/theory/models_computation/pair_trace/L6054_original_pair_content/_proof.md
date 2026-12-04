---
name: theory/models_computation/pair_trace/L6054_original_pair_content/_proof
desc: "Two actual original rows have explicit complete coefficient content and nonzero evaluation on a nonperiodic orbit."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6054_original_pair_content/_proof

## Original pairs and exact content

For T(x)=(3x+1)/2 on odd positive integers and T(x)=x/2 on even
ones, take cuts 1<=N_i<N_j, put t_i=N_i-1, X_i=T^N_i(n), and
let s_i count the odd steps before N_i. Write

    R_i(z)=3^s_i*z+C_i,             R_i(n)=2^N_i*X_i.

The integers k_i>=0 may first be regarded as arbitrary. Set K_i=t_i+k_i.
For the same-landing application, take an odd original n>=3 and h=(n-1)/2,
Y_i=T^t_i(h), a_i=s_i-O_h(t_i)>0 and kappa_i=Y_i-X_i/3^a_i>0.
Iterate this rational with its ordinary 2-adic parity until its first
integer M_i, along a word w_i of length k_i. Exactly a_i odd steps remove
the full ternary denominator: since n is odd and N_i>=1, X_i is prime
to three, so kappa_i has reduced denominator 3^a_i. The concatenated half-source prefix
and w_i has total odd count s_i and carry C_v_i.
The rational starting boundary h-2^t_i X_i/3^s_i follows that half-source
prefix to kappa_i, then w_i to M_i. Substitution into its full affine
equation gives 2 C_v_i-C_i-3^s_i=2^(K_i+1) M_i. Its cleared original row is

    G_i(z)=R_i(z)+2^(K_i+1)*M_i.

Only pairs with M_i=M_j=M are used. The combination

    H=2^K_j*G_i-2^K_i*G_j
     =2^K_j*R_i-2^K_i*R_j                            (18)

eliminates M exactly, retaining every original coefficient.

**Pair nonvanishing, re-derived.** If H(n)=0, then
`2^k_j X_i=2^k_i X_j`. When k_j>=k_i, the later X_j is
`2^(k_j-k_i) X_i`; successive actual halvings return it to X_i,
so the original is eventually periodic. When k_j<k_i, set
q=k_i-k_j. The earlier X_i equals 2^q X_j and reaches X_j after
q actual halvings. If q differs from t_j-t_i, X_j is repeated at
distinct actual times, again giving eventual periodicity. If the times
agree, the entire intervening segment is even, s_i=s_j, C_i=C_j,
and K_i=K_j, so H is the zero coefficient row. Thus a divergent
original makes every nonzero pair row in (18) nonzero at n. This
uses one actual integer orbit, not two compatible words with unrelated
sources.

The following exact factorization includes numerical content beyond a
shared literal suffix. Let the original segment from X_i to X_j have
length L=t_j-t_i, odd count O=s_j-s_i>0 and carry C_v. Put

    d=K_j-K_i,     d_+=max(d,0),     d_-=max(-d,0),
    D=2^d_+ - 2^d_-*3^O,
    B=D*C_i - 2^(N_i+d_-)*C_v.

The concatenation identity C_j=3^O C_i+2^N_i C_v gives, after removing
2^min(K_i,K_j), the coefficient row

    (3^s_i*D, B).                                    (19)

Here D is nonzero and prime to 3. Define

    q=min(s_i,v3(B)),          with q=s_i if B=0,
    e=min(v2(D),v2(B)),        with e=v2(D) if B=0,
    g0=gcd(abs(D)/2^v2(D), C_v).

Then the **entire** coefficient content of H is

    gcd(abs(H_A),abs(H_B))
       =2^(min(K_i,K_j)+e)*3^q*g0.                   (20)

Proof: the ternary content is exactly 3^q because 3 does not divide D.
The dyadic content of (19) is exactly 2^e. For any other prime power
dividing the odd part of D, the formula for B reduces its common
divisor to C_v; the remaining power of two is a unit. Thus the part
prime to six is precisely g0. Since D is prime to 3, g0 is too.
This proves (20), for positive, zero, and negative d alike.

When O=0, the raw rows R_i and R_j are identical. Equation (18) is
just a scalar multiple of one original row and has the same primitive
quality. Such pairs add no new content mechanism. The restriction O>0
in (19)--(20) therefore removes this degenerate case explicitly.

For a nonzero evaluation, put

    E_ij=2^d_+*X_i - 2^(L+d_-)*X_j.

The exact primitive quality, using coefficient l1-height, is

    Q_ij = 3^q*g0 * 2^(N_i+v2(E_ij))
                    / (3^s_i*abs(D)+abs(B)).        (21)

The extra dyadic content e cancels between valuation and coefficient
height; it must not be counted as an independent gain. Replacing
v2(E_ij) by min(d_+,L+d_-) gives a valid lower bound. If the two clearing
words have a common terminal suffix containing q_suf odd symbols, the
terminal cancellation supplies 3^q_suf content, so q_suf<=q. The
numerical factor g0 can also contribute and is not a suffix count.

The first tests used actual sources 3<=n<=127, odd, together with 2815,
following each to its certified cycle. There are 6156 nonzero coefficient
rows, with 6051 nonzero evaluations and 105 zero evaluations permitted by
eventual periodicity. Formula (20) was checked on all 6156, including
the zero evaluations and every ordering of K_i,K_j. All original coefficients, full rational clearing
words, and landing equalities were checked. The three explicit
rows at 27,31,111 replay exactly. At n=27 and cuts 18,22, q_suf=3 but
q=4, g0=1; the primitive row is

    295245*n+416993,       Q=4194304/356119.

Numerical content also occurs: n=9 at cuts 3,6 gives q=2, g0=7 and
primitive row 51*n+53. The latter is only an algebraic test, not an
original-floor selection witness. Every tested nonzero quality is
at most its original n, as the nonzero-integer size inequality requires.

**Exact remaining pair input.** On an appropriate hypothetical divergent
original, select actual same-landing pairs making (21) unbounded, or
supply a quantitative sufficient lower bound from (21). The first
integer price and any required original-cut selection must also be supplied
where that composition needs them. A finite bank, increasing q_suf,
or a large divisor by itself does not prove this full inequality.
Formula (20) makes the possible numerical repair explicit; it does not
supply its cofinal occurrence. This is an open source-conditioned
estimate, not a refuted all-start construction.

For completeness, if the full concatenated words share a terminal word
w with q_suf odd symbols, C(v_i prime w)=3^q_suf C(v_i prime)
+2^len(v_i prime) C(w). In H_B=2(2^K_j C_v_i-2^K_i C_v_j)-H_A,
the two C(w) terms cancel. Hence 3^q_suf divides both coefficients,
even after their common power of two is removed. Equation (20) identifies
the entire content rather than just this sufficient contribution.

## Scope and controls

The nonvanishing proof applies to any two actual cuts and k_i,k_j>=0
on a non-eventually-periodic positive orbit, whether or not clearing
words are supplied. The same-landing application requires the additional
full guards just stated. It has no bound on the first landing integer
and no theorem selecting pairs of unbounded quality.
The 105 zero evaluations in the finite evidence belong to eventually
periodic positive orbits and are retained as controls. On the three-minus
cycle 5,7,10, the cycle row z-5 is nonzero as a polynomial and zero at 5.
No all-orbit nonvanishing claim or five-map exclusion is made.
