---
name: theory/g2_divergence/L4766_fixed_run_bank_height/_proof
title: "Proof of the fixed-run full-bank height bound"
desc: "The entire bank has opposite valuation orders; exceptional rational relations give finite contiguous merges or finitely many ordinary sources."
tags: []
sources: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T22:06:33Z
---

# Proof of the fixed-run full-bank height bound

***

**Verification standing.** Complete author argument, tier 0, using the
classical Subspace Theorem as an imported premise. All exceptional-space
reductions below are part of this argument, not claimed source results.

Use D and f_d as in the [statement](_index.md). An accepted word has every
departure and its terminal point in D, with each d equal to the literal
2-adic departure depth. All cuts use the same positive ordinary source.
Write 2^T f_w(u)=3^O u+E. Its normalized offset satisfies
0<=delta=E/3^O<4, including delta=0 for the empty word.

## Height identity and elementary finiteness

For any seed u+4=3^m h, with 3 not dividing h, put L=log_2 3 and
theta=log_2((u+4)/(u+delta)). Since u>=4, 0<=theta<=1. With k2 and k3
the numbers of individual two and three blocks, respectively,

```text
log_2 z=L(m+O)+log_2 h-T-theta,
[m+O-(3/5)T]-(7/10)log_2 z
  =alpha2*k2+alpha3*k3-a0*m-(7/10)log_2 h+(7/10)theta,       (1)
alpha2=23/10-(7/5)L, alpha3=17/5-(21/10)L, a0=(7/10)L-1.
```

The exact bounds 3^12>2^19 and 3^5<2^8 give
19/12<L<8/5, a0>13/120, and
0<alpha3/4<alpha2/3<1/36. The seed value equals H_(3/5)(z)
when the word attains the envelope of L4762.

For a pure accepted run d^n from x to y, use F_2(x)=x+4 and
F_3(x)=11x+8. Then

```text
2^((d+1)n) F_d(y)=3^(dn) F_d(x),
2^((d+1)n) divides F_d(x)/4,
(d+1)n<log_2(x+4)+2.                                     (2)
```

Both forms are positive and the endpoint is a multiple of four.
For a word with at most s maximal runs, put eta=(3L-4)/4 and
A=log_2(u+4)+2. Real growth gives log_2(x+4)<=log_2(u+4)+eta*T
at every cut. Summing the geometric recurrence from (2) gives

```text
T <= A*((1+eta)^s-1)/eta.                                (3)
```

In particular, a fixed ordinary source has only finitely many accepted
words with a fixed bound on its run count. This elementary finiteness,
not an unproved arbitrary-switch exclusion, is used for source exceptions.

## The ordered full bank
An attaining
word may be taken empty or to start with three: removing initial twos
leaves the centre -4 unchanged and reduces its time penalty. Write its
ordinary source as

    u=4*3^m*h0-4, h0 positive odd, 3 not dividing h0.

For a nonempty accepted word starting with three, u>=8. Let k>=1 be
the number of its maximal three runs. At the start of three run j let
the accumulated counts be (s_j,a_j), and let its length be n_j>=1.
Between successive three runs there is a two run of length p_j>=1.
Let (T,O) be the full word counts and let ell be twice the length of
the final two run, or zero if the word ends with three. Define

    X = 11*h0*3^(m+O-ell-2),
    A_j = -2^(s_j)*3^(O-a_j-ell),
    B_j =  2^(s_j+4n_j)*3^(O-a_j-3n_j-ell),
    S = X + A_1+B_1+...+A_k+B_k.

These are integers. The full affine identity is exactly

    3^(ell+2)*S = 11*2^(T-2)*(z+4),
    S>0, v_3(S)=0, q:=v_2(S)=T+v_2(z+4)-2 >= T.             (13)

It follows by composing
f_2(x)+4=(9/8)(x+4) and
f_3(x)+4=(27/16)(x+4)-9/4, summing each three run as a geometric
progression, and dividing by the common 3^(ell+2). No bank term or
dyadic precision is discarded.

In the displayed bank order A_1,B_1,...,A_k,B_k, the 2-adic valuations
strictly increase from zero, and the 3-adic valuations strictly decrease
to zero. Their successive gaps are 4n_j and 3p_j at two, and 3n_j and
2p_j at three. Absolute values strictly decrease as well: the successive
ratios are (16/27)^n_j and (8/9)^p_j. The signs alternate, starting
negative. In particular every bank-only nonempty subsum is nonzero,
by its unique term of smallest 3-adic valuation.

Also

    sum_j |A_j| <= (243/115)*|A_1|,
    X/|A_1| = 11*h0*3^(m-2) = 11(u+4)/36 >= 11/3.

Thus X exceeds the sum of all negative terms. Every nonempty subsum
which contains X is positive. This proves nondegeneracy for the entire
compressed run bank, including its proper subsums. The fact that the
whole sum is nonzero alone would not have proved it. This proves nondegeneracy for actual positive sources, not for arbitrary coefficient arrays.

A contiguous bank group G has

    v_2(G)=v_2(its first term),
    v_3(G)=v_3(its last term),
    0<|G|<=|its first term|<X.                              (14)

The first two identities use unique minimum valuations; the third uses
the alternating, strictly decreasing absolute values. This permits exact
merging of a bounded segment without replacing S or its source.

## The finite exceptional-space induction

Constants in this section are ineffective and depend on the run bound. For each
fixed K>=1 and epsilon>0 there is a constant C_(K,epsilon) such that
every accepted word as above with k<=K satisfies

    q <= log_2 h0 + epsilon*log_2 X + C_(K,epsilon).          (15)

Neither a finitely generated group containing all h0 nor a height bound
on the exceptions of the ESS equation theorem is assumed. The input is the [[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|classical Subspace Theorem stated in section 2, printed page 3, of the named source edition]]. Its statement was checked against the PDF; its general proof is imported.
The induction removing its exceptional spaces is supplied here.

Fix k<=K. Initially regard the 2k bank terms as separate coordinates,
together with X. More generally partition them into contiguous groups.
A pattern fixes every run length internal to each group. Consequently
each group is

    G_i=c_i*2^(alpha_i)*3^(beta_i),

with a fixed nonzero integer c_i prime to both two and three. Equation
(14) shows that alpha_i is its original first term's 2-valuation and
beta_i its original last term's 3-valuation. The alpha_i strictly increase
from zero and beta_i strictly decrease to zero. Patterns reached below
form a finite family at every induction stage; their constants, including
all |c_i|, are charged. The initial singleton pattern has c_i=+/-1 and
no fixed run lengths.

Let P=(X,G_1,...,G_g), D=g+1, and K_pat=product_i |c_i|.
Its norms at two and three are one, and its archimedean norm is X.
Its projective height H(P) is X divided by the integer gcd of its
coordinates, so H(P)<=X. The gcd need not remain one after merging;
the following direction of the height comparison is sufficient.

At infinity and three take the coordinate linear forms. At two replace
the first coordinate form by their sum, leaving the others unchanged.
Each collection is linearly independent. Since h0 is odd and prime to
three, the normalized Subspace product is exactly

    (11*h0*K_pat*2^(-q))/X^D.                              (16)

If q>log_2 h0+epsilon log_2 X+log_2(11K_pat), (16) is less than
X^(-D-epsilon), hence less than or equal to H(P)^(-D-epsilon).
The Subspace Theorem puts all such points in finitely many proper
rational subspaces, each of which may be enlarged to a hyperplane.
All forms, dimensions and patterns at this application are fixed.

Clear the denominators of one hyperplane relation and write it as

    b_0 X + sum_i b_i G_i = 0.

Use P_0=X and P_i=G_i for 1<=i<=g. Let I={i in {0,...,g}:b_i!=0}
and B=max_(i in I) v_3(b_i)-min_(i in I) v_3(b_i), including b_0
whenever it is nonzero. A relation with only one nonzero coefficient
contains no guarded point, since every P_i is nonzero. In any remaining
relation a minimum of v_3(b_i P_i), i in I, is attained at least twice.
There are two cases.

* If two bank coordinates attain the minimum, their beta difference is
  at most B. In original bank order this difference is a sum of positive
  gaps 3n_j and 2p_j. Every intervening run length is therefore bounded.
  Together with the already fixed internal lengths of the two groups,
  this leaves finitely many possible ratios throughout the contiguous
  segment joining them. Merge that whole segment into one group. The
  sum is nonzero by (14), has the same two extreme valuations, and is
  again a fixed coefficient times powers of two and three. The number
  of bank coordinates decreases. The original X,h0,m,S and all cuts
  are unchanged. No independent least source is chosen.
* Otherwise a minimum pair contains X and one bank coordinate. For
  every bank coordinate appearing in this relation, minimality at X
  gives beta_X-beta_i<=B. If its last original term occurs after
  a_i^* odd steps, then beta_X-beta_i=m+a_i^*-2. Thus m and all
  prefix run lengths through every participating coordinate are bounded.
  Divide the relation by 3^(O-ell). After fixing these finitely many
  prefix lengths and m, the relation is a nonzero fixed multiple of
  h0 plus a fixed rational constant. It fixes h0. Hence only finitely
  many ordinary sources u occur. With at most 2K maximal runs, (3)
  bounds T for each such source, so there are only finitely many
  accepted words in this branch. Their excesses can be absorbed into
  the constant. If three or more terms share the minimum and at least
  two are bank coordinates, use the first case instead.

Induct on g. At g=1 a hyperplane exception necessarily has the second
form. For larger g, each exceptional hyperplane gives finitely many
patterns with fewer bank coordinates, or finitely many ordinary-source
exceptions. Apply the induction hypothesis to those patterns and take
the maximum of their finitely many constants and log_2(11K_pat).
This proves (15) without repeated charges of log h0. There is no
infinite descent and no unbounded family of uncharged coefficients at
fixed K. The use of ordinary positivity is essential in (3), (13),
(14) and the finite-source exception branch.

This induction also explains why simply declaring the original sum
nondegenerate was insufficient: a Subspace exceptional hyperplane has
arbitrary fixed rational coefficients. Its valuation gaps, not just the
nonvanishing of original subsums, supply the reduction.

## Envelope and logarithmic consequences

Use (15) with epsilon=1/10. Since O<=3T/4 and L<8/5, (13)--(15) give

    (22/25)T <= (11/10)log_2 h0+(4/25)m+C_K,
    T <= (5/4)log_2 h0+(2/11)m+C'_K.                       (17)

The fixed factor 11 and the negative ell+2 are absorbed in the constant
or discarded in the favorable direction. Combining (17) with (1),
alpha2/3<1/36, a0>13/120, h=4h0, and theta<=1 yields

    [m+O-(3/5)T]-(7/10)log_2 z
      <= C''_K-(409/3960)m-(479/720)log_2 h0.              (18)

For the empty word, put m=v_3(z+4). If m=0 the desired bound is immediate. If m>=1, the multiple-of-four condition gives z+4>=4*3^m and z>2*3^m, so m<(7/10)log_2 z. The fixed -7/10 in the nonempty-word estimate can be absorbed into C''_K. Together with this empty-word bound, (18) proves HG when some attaining word has at most K maximal
three runs, for every fixed K. The leading coefficient in (17) is independent of K, whereas the elementary coefficient in (3) grows with the run count.
Also, by taking epsilon sufficiently small in (15), every fixed
run class has LOG(1+delta) for every delta>0, with a class-dependent
constant. For completeness, if an initial two run has length a and is
followed by a three block, its original source satisfies
u_initial+4=4*2^(3a)*3^m*h0. The three-starting source has exponent
m+2a. With D_epsilon=1-3epsilon L/4, the total time is at most

    3a+[(1+epsilon)log_2 h0+epsilon L*m+2epsilon L*a+C]
          /D_epsilon.

Each coefficient is bounded by that of
(1+delta)[3a+Lm+log_2 h0] when epsilon is sufficiently small for
the given delta. If there is no three run, (2) gives the bound directly.
Thus the source remains fixed throughout this extension as well. The
HG statement itself uses attaining words starting with three.

No uniform bound on C''_K is proved as K grows. This proves a fixed-run class statement, not L4764 or L528. Uniform run cost, the original power boundary and unrestricted-H2 coverage remain open.

## Controls and scope

For 3x-1, the positive fixed point z=4 has signed source form z-4=0;
the nonzero positive source and pure-run premises of (2) fail. For 5x+1
the centres and bank coefficients change, and the ternary envelope
consumer is not valid unchanged. Its literal word 332223 from 14743768
to 214550063188 has (T,O)=(21,15) and
5^(7O)>2^(10O+T), giving negative consumer gain. No arbitrary-switch
exclusion for that map is asserted.

Integrality enters terminal divisibility, the least permitted positive
sources, and finiteness of the ordinary-source exceptional branches.
A family of finite words or a 2-adic source does not supply one ordinary
infinite trajectory. The fixed K is essential in the induction.
