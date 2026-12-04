---
name: theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_proof
desc: "Visible periodic-block transfer reduces a rank-one reset to a fixed image, followed by an actual-prefix equality pump."
tags: []
sources: []
created: 2026-10-27T21:10:00Z
updated: 2026-10-27T21:10:00Z
---

# theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_proof

Write G0(x)=Ax+c0, G1(x)=Jx+c1 and L(n)=floor(log2 n). The actual
state starts at z(1)=s and reads the remaining binary digits by these
maps. Suppose W=L+Q(z) is weak on every shortcut edge n>=2, with Q
positive definite and J unipotent. All norms below are those of Q.

## 1. A polynomial odd orbit and a nonzero rank-one image

No reached state can have a bounded orbit under G1. For a fixed positive
prefix p the numeral (p+1)2^k-1 has state G1^k z(p). Its k consecutive
odd shortcut steps end at (p+1)3^k-1. If the states at the sources were
bounded, their W-values would be k+O(1), whereas the endpoint length
is k log2(3)+O(1). Weakness and Q>=0 contradict this for large k.
These are finite segments from actual positive integers.

Since J is unipotent, G1^k(s) is a vector polynomial in k. Write its
nonzero leading term as k^h v, h>=1. Then Jv=v. Even weakness on
the numeral obtained by appending a zero gives ||Av||>=||v||, hence
Av!=0. Rank zero is excluded. Set w=Av and write

    A=w ell,   ell(v)=1,   lambda=ell(w),

where ell is a real row functional. Put P(r)=ell(J^r w), a polynomial
in the integer r. Fix r>=0 and append a zero, r ones, and a final zero
to a long initial ones run. Comparing before and after the final zero
and taking the leading coefficient gives

    |P(r)| ||w|| >= ||J^r w||.                                  (1)

In particular |lambda|>=1, so P is not identically zero.

## 2. A singular periodic transfer with visibility proved

Fix an odd block length t>=3, B=2^t and D=B-1. A block with value
0<a<D contains both a zero and a one. Its digit composition has a
linear part M_a of rank at most one; put mu_a=trace(M_a). Its affine
k-fold iterate is bounded by

    C(k+1) max(1,|mu_a|)^k

on any fixed initial state. Indeed M_a^2=mu_a M_a, and the affine
iterate is a matrix power plus a geometric sum. This bound includes
mu_a=0 and mu_a=1.

Let a'=3a mod D and j=floor(3a/D), so j is 0,1 or 2 and

    3a+j=jB+a'.                                                  (2)

Because t is odd, 3 is invertible modulo D, and 0<a'<D. We prove

    max(1,|mu_a'|) <= max(1,|mu_a|).                             (3)

It is enough to consider |mu_a'|>1. Write the output word with s0
initial ones and r final ones. Repeated use of A=w ell gives

    M_a'=K J^r w ell J^s0,
    mu_a'=K P(r+s0),

where K is a product of P-values from the intervening runs. Empty
products are one. Since mu_a'!=0, K!=0. The expanding eigenprojection
coefficient of the affine block iterate is a nonconstant affine
functional of its prefix state with linear part proportional to ell J^s0.
An actual output prefix q=3p+j with nonzero coefficient exists:

- For j=0 or 1, use q=2^N-1 with N respectively even or odd. Its state
  has leading term N^h v, and ell J^s0 v=1. Restricting N to either
  parity leaves that nonzero leading coefficient.
- For j=2, take q by appending a zero and then r ones to 2^N-1 with N
  odd. Appending a zero sends residue 1 to 2, and appending a one
  preserves residue 2 modulo three. Its leading state is N^h J^r w,
  and ell J^s0 J^r w=P(r+s0)!=0.

Take N large enough that p=(q-j)/3 is a positive integer and the
expanding affine coefficient is nonzero. This is visibility on actual
prefixes, not a premise about arbitrary states or independent words.

We must also keep the final suffix from annihilating this mode. Choose
a length d and input and output suffix values u,b satisfying

    3u+2=j 2^d+b.

The following choices are integral and lie in the d-bit range:

| j | allowed d | u | b |
| --- | --- | --- | --- |
| 0 | positive even d | (2^d-4)/3 | 2^d-2 |
| 1 | positive odd d | (2^(d+1)-4)/3 | 2^d-2 |
| 2 | any positive d | 2^d-1 | 2^d-1 |

For j=0,1 the output suffix is 1^(d-1)0. Its linear part sends the
eigenvector J^r w to P(r+d-1)w. Since P is a nonzero polynomial, d
can be chosen arbitrarily large in its required parity with this value
nonzero. For j=2 the suffix is all ones and J^d is invertible.

Let m_k have binary word p (block a)^k (suffix u). Equation (2) and
the initialized carry make the actual native edge 2m_k+1 -> 3m_k+2
have output word

    (3p+j) (block a')^k (suffix b).

The output norm has a nonzero |mu_a'|^k leading mode. The source norm
is at most C(k+1) max(1,|mu_a|)^k, and both lengths are O(k).
Weakness implies (3). Multiplication by three permutes the finite set
of nonzero residues modulo D. Going around each cycle makes (3) an
equality at every transition. No assertion that arbitrary singular
left factors preserve growth is used.

## 3. The zero image is fixed by J

For every positive even r take the block 1^r0. Its length t=r+1 is
odd. It has value a=D-1, and a'=D-3 has word 1^(r-1)00. Their
nonzero eigenvalue formulas, including possible zero values, are

    mu_a=P(r),   mu_a'=lambda P(r-1).

Thus the cycle equality says

    max(1,|P(r)|)=max(1,|lambda P(r-1)|).                         (4)

If P had positive degree d, both sides would be unclipped for all
large even r. Squaring gives the polynomial identity
P(r)^2=lambda^2 P(r-1)^2. Its leading coefficient gives lambda^2=1.
But P(r)^2-P(r-1)^2 then has degree 2d-1 and nonzero leading
coefficient 2d times the square of P's leading coefficient. This is
impossible. Hence P is constant, equal to lambda. Equation (4) and
|lambda|>=1 give lambda=1 or -1.

Now (1) bounds ||J^r w|| by ||w|| for every r>=0. The vector J^r w
is polynomial in r, so it is constant. Consequently

    Jw=w,   A^2=lambda A,   A^3=A.                              (5)

## 4. The post-zero odd orbit is exactly linear

Every state immediately after a zero is in the affine line c0+R w.
By Jw=w,

    G1^k(c0+xw)=G1^k(c0)+xw.

Let h0 be the degree of the vector polynomial G1^k(c0). The reached
state z(2) differs from c0 by a multiple of w, so Section 1 excludes
h0=0. We next exclude h0>=2.

For j>=1 use the actual native edge

    n_j=(20*4^j-5)/3  ->  y_j=10*4^j-2.

The source word is 11(01)^(j-1)001; the target word is 100 1^(2j) 0.
After the first zero the source has only bounded runs of ones. A
block of r ones followed by zero, with r bounded, updates the scalar
coordinate on c0+R w by x -> lambda*x+constant_r. Since |lambda|=1,
its state has norm O(j).

The target is G0 G1^(2j) z(4), and z(4) is in c0+R w. Let v0 be
the leading vector of G1^k(c0). Even weakness on G1^k z(4) gives
||Av0||>=||v0||, so Av0!=0. The target therefore has norm of order
j^h0. If h0>=2 its squared norm dominates the source's O(j^2),
contradicting weakness. Hence h0=1.

Put v0=G1(c0)-c0. Then Jv0=v0, and on the invariant affine plane

    X=c0+span{w,v0}

the odd map is exactly the translation x -> x+v0. Every zero puts
the state in X. The two spanning vectors may be dependent; the argument
also covers that case. The first-zero prefix still matters: G1 need
not be a translation on the original seed or its initial ones run.

## 5. A transfer with the same actual first-zero prefix

For every even b>=22 put

    n_b=5*2^b+3774,
    y_b=1215*2^(b-6)+14336.

The low segment is

    3774 ->1887 ->2831 ->4247 ->6371 ->9557 ->14336.

It has five odd steps out of six, so C^6(n_b)=y_b. Both y_b and
n_(b+2) start with 10. Their actual first zero therefore has exactly
the same state G0(s), and every later odd digit is a translation by v0.

For a globally translating odd map and A^3=A, the state of a word
with at least one zero is determined by its zero count Z, trailing-one
count, and the two counts of other ones classified by the parity of
the positive number of zeros to their right. One may include the
leading one in these counts: its subtraction is the same when Z is
the same. This follows from the direct expansion

    A^Z s + sum_(i=0)^(Z-1) A^i c0 + sum_(ones after the leading digit) A^(zeros to the right) v0.

For words starting with 10 the auxiliary globally translating model
with seed s agrees with the actual model, since both apply G0 before
any G1. Thus the formula is applicable to this pair of numerals.
Their exact common statistics are

| statistic | y_b and n_(b+2), even b>=22 |
| --- | --- |
| bit length | b+5 |
| zero count | b-6 |
| trailing ones | 0 |
| ones with positive even zero count to their right | 2 |
| ones with positive odd zero count to their right | 9 |
| leading-one run | 1 |

The separated low blocks give the table by direct binary expansion.
Increasing b by two adds two padding zeros to each numeral, preserving
both parity counts and increasing both zero counts by two. Therefore
z(y_b)=z(n_(b+2)) and L(y_b)=L(n_(b+2)) for all even b>=22.

Weakness yields W(n_b)>=W(n_(b+2)). Induction bounds this infinite
sequence by the finite W(n_22), whereas W>=L and L(n_b) tends to
infinity. This final contradiction proves the claim.

## Scope and controls

Every comparison uses a finite numeral of one positive integer, with
its actual leading initialization. The last equality transfer changes
the integer and is not a divergent native orbit. Positive definiteness
is used for polynomial and exponential norm growth and for W>=L.
Unipotence is used for the polynomial P and the polynomial odd orbits;
rank one is used for the scalar block eigenvalue and fixed image.

The carries, residues and six-step transfer are specific to 3x+1.
No sign change or substitution of multiplier five is presumed to
preserve them. Constants remain weak on each bounded 3x-1 and 5x+1
cycle. Those controls do not prove global boundedness for either map,
and no finite growing segment here proves divergence for any map.
