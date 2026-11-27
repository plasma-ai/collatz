---
name: theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_proof
title: "L8060: Complete mixed returns preserve the original source diagonal \u2014 proof"
desc: "Two-prime decoding covers every internal A/B state; exact word progressions give uniform nonleast moment bounds while retaining each least atom."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8060: Complete mixed returns preserve the original source diagonal — proof

***

[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the faithful quotient and source weight]]; [[theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_index|L5198 supplies the coupled originals and literal initial chain]]; [[theory/models_computation/sparse_transport/L5199_renewal_forest_source_diagonal/_index|L5199 supplies the chain-state decoding and least-source diagonal mechanism]].

Let T be the shortcut map, Q its exact burst quotient killed at o, L positive pushforward, and w_N(f)=sum_(t<N)L^t f. For a canonical state x=(j,v), put rho(x)=2^j v. An odd representative h has rank h+1. The original family uses

    B0=11510083621168371418028231,
    V0=42675344813797108805051237,
    r0>=2, t0=7 mod8,
    t0=(9V0+1)2^(-(3r0+1)) mod3^56,
    v=(2^(3r0+1)t0-1)/9, u=(1+4v)/9,
    n=(2^78(32u-5)-B0)/3^51, R=n+1, m=(3n+11)/4.

Every source is a positive canonical j=2 integer and has mass alpha_n=4/R^2. Its literal clocks 81 and 86 give 16v-1 and 9*8^r0*t0-5; its companion reaches 24u+1 at clock 78. The second source state is Q^23(pi(n)). These are the complete original guards, not independent rational phase parameters.

## Mixed-state decoding

Let the initial phase have r0>=2, t0=7 mod8, 3 not dividing t0, and the
full original ternary guard of L5198. Later t=3u, with

    D={8^r u : r>=2, u>0, u=5 mod8, 3 does not divide u}.

The later section entry is 27z-5, z=8^r u. Its two partial returns are

    F_A(z)=(3^(2r+1)u+1)/8,
    F_B(z)=(3^(2r+4)u+43)/256.                       (3.1)

Take A when F_A(z) is in D. Take B when its literal guard holds and its
endpoint is in D. The B guard is

    9^r t+1=16w, w=13 mod16,
    equivalently 9^r t=207 mod256.                  (3.2)

It makes F_A(z)=2w, outside D, so the choices never compete. After the
ordinary chain and two-letter connector the actual state is 54w-5; the
literal word OEOOE sends it to (729w-53)/16=27F_B(z)-5.

Write h for a canonical odd Q representative. Besides the chain and exit
rows of L5199, the only extra Q states are

    B1=54w-5,
    B2=(81w-7)/2.                                  (3.3)

These are canonical: B1 has j=1, B2 has j=2, and their shifted values
are prime to three. Since w=1 mod3,

    v2(B1+5)=1, v3(B1+5)=3,
    v3(B2+5)=v3(B2+2)=1.                            (3.4)

The chain states have v2(h+5)>=3 and v3(h+5)>=2. The exits have
v3(h+5)=1 and v3(h+2)>=5. Thus the three classes cannot collide.
Their exact inverses are

    w=(B1+5)/54=(2(B2+5)/3-1)/27,
    16w-1=9^r t.                                   (3.5)

The ternary valuation in (3.5) is 2r initially, and 2r+1 later. It
recovers the phase, its entry and the initial/later distinction.

For later section endpoints, A has
v3(8y-1)=2r+1 odd >=5 and y=2 mod3; B has
v3(256y-43)=2r+4 even >=8 and y=1 mod3. Each gives its unique
predecessor by dividing out that exact power of three. In contrast the
initial markers have respectively

    v3(8y-1)=2r0,
    v3(256y-43)=2r0+3.                              (3.6)

Their opposite valuation parities exclude a later predecessor of the
same type; the residues mod3 exclude the other type. Distinct initial
markers recover distinct original t0 and hence distinct n,R,m.

Consequently every full internal Q state determines its role and its
section entry. Inverting unique section predecessors either reaches its
unique original marker or contradicts the marker's absent predecessor.
There are no unequal-time mergers between different originals, or repeats
on one marker-rooted stopped path. This excludes cycles inside these
stopped paths, not cycles through omitted exits.

Choose a definite stopping rule: include a B word only when its actual B
guard and next D landing both hold; otherwise stop at the first Q state
not represented. Every omitted continuation goes into the positive exit
measure. A completed A phase uses r+1 Q states; a B continuation adds
exactly the two states (3.3). Thus the exact original-weight diagonal proved below holds for this mixed stopping rule, including initial B returns.

## Complete mixed words and nonleast source bounds

For reserves r0,...,rk>=2 and return types b_i in {A,B}, use

    t_(i+1) = g_i t_i/2^f_i + d_i/2^f_i,
    A: g_i=3*9^r_i,  d_i=3,   f_i=3r_(i+1)+3,
    B: g_i=81*9^r_i, d_i=129, f_i=3r_(i+1)+8.       (4.1)

Set A0=1,C0=0,e0=0 and

    A_(i+1)=g_i A_i,
    C_(i+1)=g_i C_i+d_i 2^e_i,
    e_(i+1)=e_i+f_i.                                (4.2)

The single binary condition is

    A_k t0+C_k = 7*2^e_k mod 2^(e_k+3).             (4.3)

Its coefficient is odd. Back-substitution proves every preceding
integrality condition and t_i=7 mod8. In the B case the denominator has
at least eight powers of two, so its condition implies (3.2), not just
rational affine equality. For all i>=1, (4.1) gives v3(t_i)=1 exactly:
the parenthesized numerator before its factor three is a three-unit.

Combine (4.3) by CRT with the unchanged condition

    t0=(9v0+1)*2^(-(3r0+1)) mod3^56.                (4.4)

Then rebuild v,n,R,m with L5198. The entire source set is one complete
positive progression

    n=n_w+Delta_w l, l>=0,
    Delta_w=3*2^(89+3 sum r_i+3k+5 b),              (4.5)

where b is the number of B letters and 0<n_w<Delta_w. There is no
deleted least source. Positivity and this last bound use the same
reconstruction n=(2^86/3^55)8^r0 t0+c, -6<c<-5, as L5199.
The B extension costs five more binary digits than A, not eight extra
digits plus another three per extension. The final three guard digits
occur once in (4.3).

For p=1,2 put D0=3*2^89, q_p=8^(-2p), s_p=q_p^2/(1-q_p),
C_p=4^p*(2p/(2p-1))*D0^(-2p). Summing every positive nonleast lift gives

    0<=S_k^(p)-H_k^(p)<=C_p s_p theta_p^k,
    theta_p=(2^(-6p)+2^(-16p))*s_p.                 (4.6)

In particular theta_1=1025/264241152 and
theta_2=1048577/72040001851883520. Weighted by each current phase's
maximum Q length r+3, the sum over all levels is at most

    C_p * q_p^2(5-4q_p)/((1-q_p)^2*(1-theta_p)).     (4.7)

The proof is the discrete bound
sum_(l>=1)(R_w+Delta_w l)^(-2p)
<= (2p/(2p-1))*Delta_w^(-2p), followed by geometric summation of
(4.5). With fixed r0=9, replace the first s_p in (4.6) by q_p^9;
the unrestricted estimate is also a valid upper bound.

All least positive atoms remain in H_k. A fixed surviving integer is
eventually the least representative of each of its nested cylinders.
The exact normalized-energy limit remains its positive surviving mass.
No term in (4.6) pays for that integer.


## The exact positive diagonal

For each original let tau_n be the number of represented states before the first omitted Q edge, possibly infinity. Put

    U_N=sum_n alpha_n sum_(0<=t<min(N,tau_n)) delta_(Q^(23+t)(pi(n))).

The decoding proves that every state in this sum has one original and one time. Hence

    ||U_N||_2^2=sum_n alpha_n^2 min(N,tau_n).

Here S_k^(p) is the total alpha_n^p over originals admitting at least k returns; H_k^(p)=4^p sum_w (n_w+1)^(-2p), with w ranging over all k-return mixed words. The distinct cylinders partition that survival set. Since their moduli grow and each fixed surviving n is eventually their least positive representative, dominated convergence and (4.6) give

    lim_(N->infinity) ||U_N||_2^2/N
      =sum_(tau_n=infinity) alpha_n^2
      =lim_(k->infinity) H_k^(2).

The latter limit has not been shown to vanish. Summability of the other lifts cannot remove any one positive surviving integer. Stopped-path injectivity does not prohibit cycles or mergers after their positive exits.


## Verification scope

This is a complete author argument for the stated scope. Exact finite tests check the displayed identities and retained witnesses; they do not extrapolate to unproved continuations. No independent verification tier is claimed.
