---
name: theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_proof
desc: "Rational digit bands, compact nonnegative matrix groups and guarded shrinking chains."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_proof

This is an author-recorded derivation of the growth input, not a natural
termination barrier. [[../library/nashida_2026_arctic_interpretation_barriers/_index|Nashida
r5, Section 11 and Appendix D]] suggests the strategy. The needed
matrix and arithmetic deductions are supplied here, without using that
unrefereed source's reported formal checks as premises.

## 1. Statement and conventions

Let N0,N1 be finite square matrices over the nonnegative integers, and let
u,c be nonnegative integer vectors. For the binary digits w below the
leading 1 of n, put V(n)=u^T N_w c. Assume:

- V(n)=0 when 3 divides n;
- for some cutoff H, V(Tn)<=V(n) for every n>=H with 3 not dividing n
  and n not congruent to 7 modulo 8.

Here T(n)=n/2 or (3n+1)/2 according to parity. An index is relevant if it
is reached from u by some digit word and can reach c by another word.
Restrict to the relevant indices. This preserves V and every matrix entry
between relevant indices: every intermediate state of a contributing path
is relevant too.

**Claim.** In each strongly connected component, every entry of every
digit product is 0 or 1. Consequently V(n)<=C(ell(n)+1)^d for some C,d,
where ell(n)=floor(log_2 n). This includes components killed by some words.

The claim is about the masked value on prime-to-3 inputs. Without the
zero-on-multiples hypothesis, or after arbitrary deletion of weak steps,
it is false. The reduced-map counterexample in
[[theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth/_index|L1203]]
is not covered. It also gives no constant bound on V and no rule-removal
contradiction by itself. For the first omitted hypothesis, V(n)=n[3 divides n]
is a finite natural automaton value, is zero on every prime-to-3 trajectory,
and has exponential growth on multiples of 3.

Use ||A||=sum_ij |A_ij|, a submultiplicative matrix norm. If the relevant
set is empty, the claim is immediate. Otherwise put

    G=max(1, sup{ ((N_w)_ii)^(1/|w|) : |w|>=1, i relevant }).

This is finite: ||N_w||<=d W^|w|, with W=max(1,||N0||,||N1||), and a
diagonal loop can be repeated, so (N_w)_ii<=W^|w|. Directly, the elementary
row-sum norm also bounds the same roots. By definition every diagonal
entry is at most G^|w|, including the empty word.

In a strongly connected component S choose, for each i,j, a word v from
j to i of weight at least 1. Then

    (N_w)_ij <= (N_wv)_ii <= G^(|w|+|v|).

Taking the largest of these finitely many return lengths gives
||N_w^S||<=C_S G^|w|. In particular, G=1 proves the 0/1 assertion. It
remains to exclude G>1.

## 2. Guarded backward chains force the maximal average rate

Write F(w)=log(max(1,||N_w||)) and

    A_q=2^(-q) sum_{|x|=q} F(x).

We prove q log G<=A_q for every q>=1. Fix a nonempty word w of length L
and a relevant index z with d_w=(N_w)_zz>=1. Relevance supplies words
v_in,v_out with positive entrance and exit weights. Thus

    V(val(1 v_in w^k v_out)) >= d_w^k.

Let R=2^L-1, a=val(w), U_k=val(1 v_in w^k), and
X=R val(1 v_in)+a>0. Induction gives

    R U_k+a=2^(Lk) X,
    R val(w^m)+a=2^(Lm) a.

Put b0=v_3(X). For any fixed t>b0 set Y_hi=U_(2t)>=3^t and

    nu=a+R(Y_hi mod 3^t).

Then nu=2^(2Lt)X-3^t R floor(Y_hi/3^t), so v_3(nu)=b0 and
0<nu<3^t R. In lowest terms nu/(3^t R)=a'/b, with

    b=3^alpha b'',  3 not dividing b'',  b'' dividing R,
    alpha>=t-b0,  0<a'<b.

For each m let y_m=val(1 v_in w^(2t+m) v_out). The displayed lower
bound and the zero-on-multiples hypothesis imply 3 not dividing y_m.
The selected guarded inverse proved in [the arithmetic argument](arithmetic.md),
Section 1, gives a predecessor n_m through t odd steps, at most 6t total
steps, and all intermediate values at least y_m. Its high/middle/low bands
are

    n_m=floor(Y_hi/3^t)*2^(h+p_m+Lm)
        +Theta_m*2^(h+p_m)+Y'_m,
    p_m<=6t,  0<=Y'_m<2^(h+p_m),  h=|v_out|,
    Theta_m=floor((val(w^m)+2^(Lm)(Y_hi mod 3^t))/3^t).

This uses the already proved inverse table J=3..6; it does not use the
unguarded inverse table of the source. All points exceed H when m is
sufficiently large. Now

    Theta_m=floor(2^(Lm) nu/(3^t R)).

For completeness, the floor identity needs a small congruence check.
Writing Q=3^t R, the numerator 2^(Lm)nu is congruent to a modulo R.
Its remainder modulo Q is positive, since v_3(nu)<t, and is at least a:
this follows from 0<=a<=R, also when a=R. Subtracting a therefore does
not change the floor after division by Q. The preceding identities give
the assertion. Mere nondivisibility by Q without this congruence would
not justify it.

Hence the middle Lm binary digits of n_m are the first Lm digits of the
fixed rational a'/b. The high word is fixed with t; the low word has length
at most h+6t. Weak descent gives V(n_m)>=d_w^(2t+m).

Here is the frequency estimate for the rational digits, with its proof.
For a fixed q>=1 put c3=1+v_3(qL). If alpha>=c3, set
J=3^(alpha-c3), P=2LJ. The aligned q-digit blocks are determined by the
residues 2^(qi)a' modulo b. Divide their indices into runs

    i=i0+2L(J s+j),  0<=i0<2L,  0<=j<J.

Within a run, these J residues are distinct and congruent modulo b/J.
Indeed 4^(qL)=1 modulo b'', and v_3(4^(qL)-1)=c3, so its order modulo
3^alpha is J. The valuation identity follows by the binomial formula:
v_3(4^e-1)=1 for 3 not dividing e, and cubing adds exactly one to the
valuation. The same identity applied to differences of exponents proves
the asserted order. The numerator is a unit modulo b.

A prescribed q-digit block corresponds to a half-open interval of length
b/2^q. At most J/2^q+1 of the run's residues lie in that interval. At
most n/J+2L runs suffice to cover the first n indices, so the count is
at most

    (n+P)(2^(-q)+3^(c3-alpha)).

If alpha<c3 the same bound with P=2L is trivial. Thus the sum of any
nonnegative function of these blocks is bounded by that coefficient
times its sum over all q-bit words.

Split the Lm middle digits into floor(Lm/q) blocks and a short remainder.
Submultiplicativity of ||.||, and fixed high and bounded low words, give

    (2t+m) log d_w
      <= C_t+(Lm/q+P)(1+2^q*3^(c3-alpha)) A_q.

First let m tend to infinity, with t fixed. Then let t tend to infinity;
alpha>=t-b0. This yields q log d_w<=L A_q. Taking the supremum of the
diagonal roots proves q log G<=A_q. The order of these two limits is
essential because P grows with t.

## 3. A component with a uniform normalized lower bound

Suppose G>1. For each strongly connected component S, let

    psi_S(w)=G^(-|w|)||N_w^S|| <= C_S,

increasing C_S to at least 1 if necessary. These functions are
submultiplicative. If none has a positive uniform lower bound, choose
for each S a word y_S with psi_S(y_S)<1/(2 C_S^3). Concatenate all of
these words to z. For each S the other two portions have norm at most
C_S, so C_S psi_S(z)<1/2. The word z is nonempty: the empty product
has norm |S|>=1. Replace z by a positive power if needed so that G^q>=2,
where q=|z|; this preserves C_S psi_S(z)<1/2.

For any word made of r aligned q-blocks, let K_z be the number equal to
z. Factoring at those occurrences gives, within each component,

    psi_S(x)<=C_S*2^(-K_z(x)).

To bound the full product, expand its paths at q-block boundaries. A
path changes component at most d-1 times, where d is the number of
indices. Each such block has normalized norm at most a fixed finite M;
internal runs have the preceding bound. At most d-1 occurrences of z
are lost in crossing blocks. There are at most a fixed constant times
(r+1)^d choices of crossing positions and their boundary states. Thus
for a constant K>=1 independent of r and x,

    ||N_x|| <= K(r+1)^d G^(rq) 2^(-K_z(x)).

This is also the ordinary polynomial-times-exponential upper bound on
all products if the factors 2^(-K_z) are omitted. The right side is at
least 1 since G^q>=2 and K_z<=r. Taking log(max(1,||.||)), and averaging
uniformly over the r q-blocks, gives

    A_(rq) <= log K+d log(r+1)+rq log G-r*2^(-q) log 2.

Section 2 contradicts this for large r. Therefore some component S
satisfies c0<=G^(-|w|)||N_w^S||<=C0 for every word, with c0>0 and
C0>=1. Its matrices remain nonnegative.

## 4. Compact matrix limits supply a minimal-rank idempotent

Write D_w=G^(-|w|)N_w^S. The closure Sbar of {D_w} is a compact matrix
semigroup containing I. Multiplication is continuous, so it remains
closed under multiplication. Every element is nonnegative and has norm
between c0 and C0; in particular none is zero.

Choose A in Sbar with smallest rank r. There is an idempotent power
limit P of A. Here is an elementary linear-algebra proof, so no
compact-semigroup theorem is a premise. Bounded powers imply every
eigenvalue has modulus at most 1, with no nontrivial Jordan block on the
unit circle. Choose an unbounded sequence n_j of positive integers for
which all unit-modulus eigenvalues raised to n_j tend simultaneously to
1. Pigeonhole approximation on their finitely many arguments gives
such a sequence; if its approximating exponents are bounded, they give
an exact common period and its multiples instead. Eigenvalues of
modulus less than 1, including their Jordan blocks, tend to zero.
Therefore A^n_j tends to the projection P onto the peripheral
eigenspaces. It is real, lies in Sbar, and P^2=P.

Rank(P)<=rank(A)=r, while minimality in Sbar gives rank(P)>=r.
Thus rank(P)=r>=1. Also P is nonnegative. Since an idempotent has
trace equal to its rank, P_zz>0 for some index z.

## 5. The corner group is finite, without a pivot-basis assumption

Let H=P Sbar P. It is compact and closed under multiplication, with
identity P. Every A in H has rank r and PA=A=AP, so its restriction
to im(P) is invertible. The power-limit argument of Section 4, applied
to A, gives an idempotent limit of rank r. An idempotent of full rank
on im(P) is the identity there, hence this limit is P. Taking one lower
power shows that A has an inverse in H. Thus H is a compact group.

Consider the pointed cone

    K={v>=0:Pv=v}=P(R^d_+).

The equality holds since P is nonnegative and idempotent. This cone
is generated by the finitely many columns of P and spans im(P).
Remove zero and redundant ray generators. Each remaining ray is
extreme: if its generator v is a sum of two cone elements, express
both as nonnegative combinations of the remaining generators. If the
combined coefficient of v is less than 1, v was redundant; if it is
greater than 1, a nonzero sum of nonnegative vectors is zero; if it
equals 1, all other coefficients vanish. The cone therefore has
finitely many extreme rays, and these span im(P).

Every A in H, as well as its inverse, preserves K, so A permutes its
extreme rays. The resulting homomorphism from H to a finite symmetric
group is injective. Indeed an element in its kernel multiplies each
extreme-ray generator by a positive scalar lambda. Bounded positive
and negative powers force lambda=1 on every ray, and the rays span
im(P). Such an element is P. Consequently H is finite.

There is an integer h>=1 with A^h=P for every A in H, and a positive
separation d_H between its distinct matrices. If H is a singleton,
any positive d_H can be used. This proof does not require K to be
simplicial, nor a basis selected among coordinates of P.

## 6. A family uniformly heavy in one diagonal entry

For a word v put pi(v)=P D_v P, an element of H. Choose a word w with
Delta=D_w-P so small in norm that

    ||Delta|| < min(1, d_H/C0^4, P_zz/(6 C0^2)).

It exists since P is in Sbar. For arbitrary words a,b,

    pi(a w b)-pi(a)pi(b)=P D_a Delta D_b P.

Both terms belong to H and their distance is less than d_H. Therefore
they are equal. Taking a=b empty also gives pi(w)=P. With h the common
exponent of H, define

    w(eps)=(w eps_1)^h ... (w eps_r)^h w.

Repeated insertion of w gives pi(w(eps))=P for every binary word eps.
For r>=1 write w(eps)=w x w. The same identity gives pi(x)=P, and

    D_(w(eps))-P
      =P D_x Delta+Delta D_x P+Delta D_x Delta.

Its norm is at most 3 C0^2 ||Delta||<P_zz/2. For r=0 the difference
is Delta and the same diagonal bound holds. Hence

    (N_(w(eps))^S)_zz >= (P_zz/2) G^|w(eps)|

uniformly over all eps. Entrance and exit words for the relevant z
transfer this bound to V, with fixed words v_in,v_out. Empty w causes
no difficulty: h>=1 and each varying block still has positive length.

The argument uses a uniform bound on every normalized product, not
an estimate on individual digits raised to the number of repetitions.
Consequently its error does not accumulate with |eps|.

## 7. The guarded heavy-family contradiction completes the proof

The polynomial upper bound from Section 3, with its contraction factors
omitted, is V(n)<=C(ell(n)+1)^d G^ell(n). Section 6 supplies exactly
the heavy-family lower bound in [the arithmetic argument](arithmetic.md), Section 3.
That section gives a direct integer proof of their incompatibility with
guarded weak descent and zero values on multiples of 3. Its chain is
2^(3j)z-5 -> 9^j z-5 -> y, and its residue choice forces 3 dividing z.
It uses the subset-sum cover modulo powers of 3 and j a multiple of 6;
all points eventually exceed H. It is already proved there with explicit
constants, rather than taken from the source's unguarded shrinking chain.

Thus G>1 is impossible. For G=1 the return-path bound in Section 1
gives (N_w^S)_ij<=1 for every internal product. Counting the at most
d-1 component crossings as in Section 3 now gives a polynomial bound
on V for every numeral. This proves the claim in Section 1.

## 8. Scope, controls, and the next missing link

This is a statement about finite numeral automata and actual finite
positive integer trajectories. Relevance gives finite words, the inverse
construction is integral, and the shrinking comparison uses finite
positive chains; no 2-adic orbit is substituted for any of them.

The selected inverse and the shrinking chain use the particular +1 map:
(2^J y-1)/3 and the offset -5 with multiplier 9/8. The congruence proof
uses powers of 3 and coprimality to 3. It is not a uniform assertion for
3x-1 or 5x+1. More basically, growth classification is no termination
certificate: constant automaton values are compatible with cycles.
The cycle controls remain uncertified.

For the later-stage repair, take W(n)=V(n)[n outside E4][3 not dividing n].
The exact rule hypotheses in [[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_index|the live-label mask construction]], Section 1, give the
guarded weak descent used here. The mask is a finite-state construction;
restricting to its relevant indices is permitted. Therefore its internal
products are 0/1 and W has polynomial growth. This application is valid
after any deletions among the 14 forced-hit copies, provided A, all B and
all 50 live copies remain. It is not valid for arbitrary deletions of
live rules.

**Remaining gap.** Polynomial growth by itself does not force
W(x0)<number of uses along a length-O(k) segment: its degree may exceed
one. The natural sum-product configuration comparison for each of the
specified expanding block pairs is still OPEN. No initial or staged
natural-matrix barrier is claimed from this growth theorem alone.
