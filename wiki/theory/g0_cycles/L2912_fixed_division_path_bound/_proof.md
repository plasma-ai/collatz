---
name: theory/g0_cycles/L2912_fixed_division_path_bound/_proof
desc: "A separated rotation bounds complete fixed-division contexts, and integer endpoint spacing bounds their dwell."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2912_fixed_division_path_bound/_proof

Use the [claim's](_index.md) notation. The case H=0 has no holes.
The proof concerns ordinary positive integer paths throughout.

## Literal sizes and a height bound for k

For a return W(k,r), let w be the old landing and y its terminal
hole. The literal identities in the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete
return analysis]] give

\[
 w=2^{r+2}t-1,\quad y+1=4\,3^rt,\quad
 h=\frac{2^{k+1}w-5}{9},\qquad t\in\mathbb Z_{>0}.
\]

In particular w>=3. Put s=r+2, M=2^(k-1)-1, d_0=4M/9,
tau=log(3/2), beta=(k-1)log2 and
lambda=(3/2)^s/2^(k-1). Then

\[
 y+1=\lambda(h+1+d_0),\qquad
 \frac{d_0}{h+1}=\frac{2^{k+1}-4}{2^{k+1}w+4}<\frac1w\le\frac13.
\]

Every integer hole exceeds 4b/3. Thus
2/3<(y+1)/(h+1)<3/2, giving 1/2<lambda<3/2. The exact
comparisons 3^5<2^8 and 3^2>2^3 imply
5/3<log2/tau<2. Consequently

\[
 s\le2k-2,\qquad3r\ge5k-15,\qquad s\ge k-1.                 \tag{1}
\]

For the last inequality k=2,3 follow from s>=2. For k>=4,
s>(5/3)(k-2)>=k-1 suffices.

The source bound h<2b gives
2^(k+r+3)<18b+2^(k+1)+5. Since
2^(k+r+2)>2^(k+1)+5, we get 2^(k+r+2)<18b<32b.
It follows that k+r<=H+2; combine this with (1) to obtain

\[
                         8k\le3H+21.                         \tag{2}
\]

Also w>=3 gives 2^(k+1)<6b, hence k<=H+1. In particular
k<=H/2 when H>=21.

## Separated residues bound complete contexts

Set L=ceil(2H/(3(k-1))) and eta=LM/(3b). On any L-return
context write z_i=h_i+1 and

\[
 u_j=\left(\sum_{i<j}s_i\right)\tau-j\beta.
\]

The affine identity gives
log(z_j/z_0)=u_j+sum_(i<j) log(1+d_0/z_i).
Here 0<d_0/z_i<M/(3b). The range of the u_j is therefore
less than tau+eta, and their residues modulo tau are
-j beta, for j=0,...,L.

For H>=256 these residues are separated on the circle by more
than eta. Indeed, for an index difference 1<=j<=L put
D=j(k-1). The two integers neighboring D log2/tau satisfy
1<=q<=2D<=2(H+k-2)<=3H. Qualified L328 gives

\[
 |(D+q)\log2-q\log3|>\frac1{720(3H)^{14}}.
\]

This exceeds eta, since eta<H 2^(k-1)/(3*2^H) and
2^(H-k+1)>240*3^14*H^15. To verify the latter uniformly,
(2) gives 8(H-k+1)>=5H-13. The exact initial and
monotonicity checks are

\[
 2^{5\cdot256-13}>(240\,3^{14})^8\,256^{120},\qquad
 2^5\,256^{120}>257^{120}.
\]

For 10<=H<256 the retained exact remainder enumerates every
2<=k<=min(H+1,floor((3H+21)/8)), every 1<=j<=L and both
neighboring q. With A=2^(D+q) and B=3^q, it checks

\[
 (3b-LM)\max(A,B)>3b\min(A,B).
\]

In particular eta<1 and max(A,B)/min(A,B)>1/(1-eta)>exp(eta).
Thus the required separation holds throughout this finite range.
These parameter ranges are complete supersets, independent of any
census of paths at larger heights.

The range of the u_j must now be less than tau. Otherwise its
minimum and maximum have residues separated by at most eta.
All residues are distinct. Choosing the index of the unique
minimum fixes every lift into its following interval of width tau,
and u_0=0 fixes the common translation. There are at most L+1
complete s-contexts, hence at most L+1 complete physical words.

## Ordinary spacing bounds dwell

Equal contexts ending at distinct ordinary holes y,y' satisfy
2^E(y-y')=3^S(x-x'), with S=sum s>=L(k-1)>=2H/3. Therefore
3^S divides y-y', impossible because
0<abs(y-y')<b=2^H<3^S, using 3^2>2^3. A repeated endpoint on the path
would produce a fixed-k ordinary cycle, which L2911 excludes.
This is where the proof needs one ordinary path; rational
endpoints do not have the stated nonzero integer spacing.

If N>=L, the N-L+1 contexts are all different, so
N-L+1<=L+1 and N<=2L. If N<L the conclusion is immediate.
By (1) the physical length is at most

\[
 2L(2k-2)\le\frac{8H}{3}+4k-\frac{16}{3}
            \le\frac{25H+31}{6}\le5H
\]

for H>=10. The first inequality uses
3(k-1)L<=2H+3(k-1)-1. The complete literal graphs at 1<=H<=9 check both
conclusions directly. Their largest fixed-k physical path lengths
are respectively 0,0,0,2,0,2,3,5,4. This finite check also covers
the heights below the residue argument's range.

## The cost of changing k in a cycle

Let d count the cyclic changes in k in an ordinary cycle of the
stated forms. L2911 excludes d=0; a nonconstant cyclic sequence
has d>=2. Its d maximal constant-k runs give K<=5Hd.

For completeness, the required height-to-period comparison uses
the ordinary minimum m and maximum X. The minimum is an old
landing, followed by r exponent-one steps to a hole y. Thus
m+1=2^(r+2)t and y+1=4*3^r t with t>=1. The integer
comparison 3^5<2^8 gives 64(y+1)^5<=(m+1)^8.
Also X<4b<3(y+1), so X<2(m+1)^(8/5).
The cycle product and qualified L328 give

\[
 \frac{\log2}{360K^{133/10}}
 <E\log2-K\log3\le\frac K{3m},\qquad m<240K^{143/10}.
\]

Since m+1<241K^(143/10), X<2(241K^(143/10))^(8/5)<2^14 K^23;
the last constant uses 241^8<2^65. Since X>b,
H<14+23 log_2 K. Hence

\[
                     K<d(70+115\log_2K).                       \tag{3}
\]

When d=2, the right side at K=2900 is less than
140+230*12=2900, since 2900<4096. The difference
K-140-230 log_2 K increases thereafter, using log2>1/2.
Thus K<2900. This finite remainder can be excluded without a
large published convergence floor.

For each 2<=K<2900 put E_0=bitlength(3^K), so 2^E_0 is the
smallest power of two exceeding 3^K. Every positive cycle has
E>=E_0. The elementary inequality log(u)>1-1/u for u>1 and
the cycle product imply

\[
 m<\frac{K\,2^E}{3(2^E-3^K)}
   \le\frac{K\,2^{E_0}}{3(2^{E_0}-3^K)}.                    \tag{4}
\]

The complete exact check of (4) bounds the integer m by 860946;
the largest rounded bound occurs at K=2301, E_0=3647. The
retained stopping check iterates every odd start from 3 through
860945 until it falls below its start. All 430472 starts do so;
the largest required number of odd steps is 111. Induction on
the starting integer, together with removal of powers of two,
shows that every positive integer at most 860946 reaches one.
A hypothetical cycle with such a minimum is therefore trivial,
whereas a hole-return cycle cannot contain one. This excludes
d=2 and proves d>=3. The computation is a complete finite
remainder after (3), not an extrapolated search for cycles.

More generally set v=K/d and L_0=log_2(4d). At
v_0=512L_0, the right side in
v<70+115 log_2(dv) is 875+115L_0+115 log_2 L_0,
which is smaller than 512L_0. Indeed
397L_0-115 log_2 L_0-875 is positive at L_0=3, using
log_2 3<8/5, and
increasing thereafter. The difference
v-70-115 log_2(dv) increases for v>=v_0. This proves
K<512d log_2(4d).

For 3x-1 the positive logarithmic correction and fixed-k exclusion
used here are unavailable. For 5x+1 the multipliers and source
identities change. The evidence retains the four standard positive
control cycles. No uniform bound on d or arbitrary old suffixes is
obtained, so the changing-division and whole-target gaps remain.
