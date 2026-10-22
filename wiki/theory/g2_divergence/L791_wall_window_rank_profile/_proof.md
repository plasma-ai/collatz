---
name: theory/g2_divergence/L791_wall_window_rank_profile/_proof
desc: |
  A common recurrence across the top zero row supplies a shifted-kernel
  basis; nonzero frame minors give the reverse rank inequalities.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L791_wall_window_rank_profile/_proof

**Verification record.** Self-contained author argument by Plasma AI,
tier 0. No external square-window or field-frame theorem is assumed.
The complete-frame version and the weaker top-run version are both
proved below; the latter uses L790's proved polynomial condensation
identity at author standing.

## A recurrence through the top row

Reversing the rows of T_(m,n) gives the Hankel matrix with entries
theta_(n-m+i+j), 0<=i,j<=m, without changing rank.

First suppose r>=1. For each n=c,...,c+g-1, this Hankel matrix at
row r is singular, while its leading r by r submatrix has nonzero
determinant S_(r-1,n-1), up to row-reversal sign. There is consequently
a unique normalized vector (q_0,...,q_r), q_r=1, in its kernel:
solve the first r equations using that invertible submatrix; the last
equation follows from singularity and rank at least r.

The vector gives the relations

\[
 \sum_{h=0}^r q_h\theta_{t+h}=0,
 \qquad t=n-r,\ldots,n.                            \tag{1}
\]

For successive n these vectors agree. Indeed the r shared equations
at t=n-r+1,...,n have coefficient matrix the Hankel minor with
nonzero determinant S_(r-1,n). With q_r=1 they determine the other
coefficients uniquely. All these minors lie on the assumed top frame.
Thus one normalized vector satisfies (1) throughout

\[
 c-r\le t\le c+g-1.                               \tag{2}
\]

For r=0 take q_0=1; (2) is exactly the prescribed zero segment in
row zero, so the same conclusion holds.

## Independent kernel vectors in the square

Fix m=r+i and n=c+j, with 0<=i,j<g. The Hankel form of T_(m,n)
has entries theta_(n-m+h+l), 0<=h,l<=m. Insert the coefficient
vector q into columns s,...,s+r and put zero in the other columns.
This is a kernel vector whenever 0<=s<=i and every starting index
n-m+h+s lies in (2). Equivalently,

\[
 \max(0,i-j)\le s\le\min(i,g-1-j).                 \tag{3}
\]

The number of integers in (3) is

\[
 d=\min(i+1,g-i,j+1,g-j).                           \tag{4}
\]

This follows by the four choices of whether i<=j and i<=g-1-j;
each choice gives the corresponding minimum in (4). The shifted
vectors are independent: in a linear combination, the largest shift
with nonzero coefficient has a final nonzero coordinate q_r=1 that
no smaller shift reaches. Thus nullity is at least d.

## The nonzero frame gives the reverse bound

For the complete-frame version the required frame is a hypothesis.
For the top-run version, the following argument first constructs it.

Write epsilon_t=sum_(h=0)^r q_h theta_(t+h). The preceding argument
uses only the top row and its unit row above: epsilon vanishes for
c-r<=t<=c+g-1, and every interior matrix has at least the d kernel
vectors in (3). In particular the entire proposed square is zero.
The two flanking nonzero determinants imply

\[
 \epsilon_{c-r-1}\ne0,\qquad \epsilon_{c+g}\ne0.    \tag{5}
\]

Indeed q would otherwise be a nonzero kernel vector of the corresponding
flanking Hankel matrix: all its other row relations are already zero.

To obtain the left frame, let L_i=S_(r+i,c-1). We have L_(-1)
and L_0 nonzero. Condensation at (r+i,c-1), for 0<=i<g, gives
L_i^2=L_(i-1)L_(i+1), because its neighbor inside the square is
zero. Induction makes L_1,...,L_g nonzero. The right frame follows
in the same way. These divisions occur over the field, by values already
proved nonzero. They are used only to establish the parity geometry
when F=F_2, never to compute an integer lift modulo 2^q.

For the bottom frame fix 0<=j<g and consider its Hankel matrix at
(r+g,c+j), of order r+g+1. Suppose v is a kernel vector and regard
its coordinates as a polynomial of degree at most r+g. Divide it by
the monic polynomial q to write v=q h+p, with deg h<=g and
deg p<r. For the r rows whose starting indices are
t=c-r,...,c-1, every term of qh lies in the zero range of epsilon.
The remaining equations on p have invertible coefficient matrix with
determinant S_(r-1,c-1), up to row-reversal sign. Thus p=0.
For r=0 this step is empty and p is already zero.

If h is nonzero, let s_min and s_max be its first and last nonzero
coefficient indices. The matrix's row-start range is
[c+j-r-g,c+j]. If s_min<=g-j-1, the row starting at
t=c-r-1-s_min has exactly one potentially nonzero epsilon term:
h_(s_min) epsilon_(c-r-1). All later terms lie in the zero range.
Equation (5) gives a contradiction. Hence s_min>=g-j.
But then s_max>=g-j, and the row starting at t=c+g-s_max is
available. Its last nonzero term is h_(s_max) epsilon_(c+g), while
every earlier term lies in the zero range. This again contradicts (5).
Thus h=0 and v=0. The bottom matrix is invertible. Together with
the side-frame corners, this proves the entire nonzero perimeter from
the weaker top-run data.

We can now use the same upper rank bounds in either version.

Write N=m+1. The top-frame minor at (r-1,n) is an invertible r by r
submatrix of T_(m,n), so nullity is at most N-r=i+1. For r=0 this
is the elementary bound nullity<=N.

The bottom-frame matrix at (r+g,n) is invertible of size N+(g-i).
Deleting its last g-i rows and last g-i columns gives T_(m,n).
Each deletion lowers rank by at most one. Hence its rank is at least
N-(g-i), giving nullity at most g-i.

The left-frame matrix at (m,c-1) is invertible and differs in column
center by j+1. If j+1<=N, its last N-(j+1) columns coincide with
the first N-(j+1) columns of T_(m,n). They are independent, so
nullity is at most j+1. If j+1>N the same bound is automatic.
The right-frame comparison similarly gives nullity at most g-j.
Taking the minimum proves equality in (4).

## Integer divisibility

For an integer matrix of size N and rank N-d modulo 2, perform
binary row elimination and lift its row swaps and row additions to
integer row operations. The resulting integer matrix has d rows
whose entries are all even. These operations preserve its determinant
up to sign. Factoring 2 from each of those rows proves divisibility
by 2^d, including when the determinant is exactly zero.

Apply this to each matrix in the given parity window. Depth d>=q
forces its determinant to be zero modulo 2^q. No reverse valuation
bound follows: additional cancellation can give higher valuation or
exact zero, even at a fixed window depth. The boundary layers d<q
and their propagation remain separate data.
