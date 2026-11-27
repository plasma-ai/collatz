---
name: theory/g1_tower/L3733_positive_drift_window_finiteness/_proof
desc: A nonzero odd elimination coefficient bounds the initial state by the two window lengths; positive drift forces both lengths to be sublinear and contradicts that bound.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# theory/g1_tower/L3733_positive_drift_window_finiteness/_proof

Let a>=3 be odd, c in {-1,1}, and all x_t positive integers in one
actual shortcut orbit. Two equal increments of length h beginning at
t and t+g give affine equations

    2^h x_(t+h)=a^r x_t+kappa,
    2^h x_(t+g+h)=a^r' x_(t+g)+kappa',
    2^g x_(t+g)=a^o x_t+e,

where r,r',o are the corresponding odd counts. All carries have the
same sign c (or are zero). If a length-g word has odd positions
j_1<...<j_o, its carry is c sum_(i=1)^o 2^j_i a^(o-i).
Since j_i<=g-o+i-1,

    |e|<=2^(g-o)(a^o-2^o)/(a-2)<a^o 2^(g-o).

In particular |kappa|,|kappa'|<a^h and, because their signs agree,
|kappa'-kappa|<a^h. With A=a^r-2^h and B=a^r'-2^h,
elimination of the equal increments gives

    Lambda=2^g A-a^o B,
    Lambda x_t=B e+2^g(kappa'-kappa).                 (1)

The expansion 2^g a^r-2^(g+h)-a^(o+r')+a^o 2^h
has exactly one odd term. Thus Lambda is an odd nonzero integer.
Also |B|<a^h and a^o 2^(g-o)>=2^g. Taking absolute values in
(1) yields the useful bound

    x_t<2a^(h+o)2^(g-o).                              (2)

This step uses ordinary integer slopes and the same source, not just
two independently realizable words.

## Drift contradiction

Suppose log2 x_j=lambda j+o(j), lambda>0, and infinitely many
window coincidences occur. Their largest endpoints L=t+g+h tend
to infinity. The identity is symmetric in g,h, so choose h<=g.
Define

    E_L=max_(0<=j<=L)|log2 x_j-lambda j|=o(L).

Positivity and x_t+x_L=x_(t+h)+x_(t+g) imply
lambda h<=2E_L+1. Thus h=o(L). For the last length-h increment
v=x_L-x_(L-h), the actual affine slope has nonzero integer numerator
a^r'-2^h. Its carry has absolute value less than a^h, so

    |v|>=2^(-h)(x_(L-h)-a^h).

Now log2 x_(L-h)=lambda L+o(L), whereas h=o(L); hence the
subtracted term is negligible and log2|v|>=lambda L-o(L).
The equal first increment satisfies

    |v|<=x_(t+h)+x_t<=2^(lambda(t+h)+E_L+1).

It follows that g=L-(t+h)=o(L), and hence t=L-o(L). But (2),
with o<=g and fixed a, gives log2 x_t=O(g+h)=o(L), contradicting
log2 x_t=lambda L+o(L). Only finitely many coincidences exist.

## Fourth moment and logarithmic mass

Let c_h(v) count starts t with t+h<N and x_(t+h)-x_t=v. The
number of unordered pairs of such starts, summed over h and v, is
P(N). Parseval applied to the time-lag decomposition gives

    integral|F_N|^4=N^2+2sum_(h=1)^(N-1)sum_v c_h(v)^2
      =2N^2-N+4P(N).                                 (3)

P counts both twin window descriptions when g!=h, and only one when
g=h; (3) includes the touching-window multiplicities correctly.
Finiteness makes P(N) eventually constant. To pass to mass, write
X=|F_N|^2 and S2=integral X^2. The function
g(x)=log(1+x)/x=integral_0^1(1+tx)^(-1)dt is convex on x>=0.
Apply Jensen in the probability measure X/N times Haar measure:

    integral log(1+X)>=N^2/S2 log(1+S2/N)
      >=log(N+1)/(2-1/N+4P(N)/N^2).                   (4)

The last inequality uses S2>=N^2. Equations (3)--(4) give the
claimed asymptotic lower bound. The full denominator in (4) is needed
at every cut with P(N)>0. No step establishes drift from H1 or turns
this necessary mass lower bound into the commissioned upper bound.
