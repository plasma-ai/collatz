---
name: theory/models_computation/fixed_source_rigidity/L11300_cofinal_native_sum_guards/_proof
title: "L11300: proof"
desc: "Difference Hankel units supply cofinal useful GE rows, without supplying the full primitive conductor or an upper price."
tags: []
sources: []
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11300: proof

***

Put c=p-q=115 and rho=p/q. Every positive path is strictly increasing and
y_(s+j)<(y_s+1)rho^j. Equal length-l digit factors beginning at a<b give

    q^l (y_(b+l)-y_(a+l))=p^l(y_b-y_a).

Thus q^l divides the fixed positive ordinary integer y_b-y_a. An
eventually periodic binary tail would allow unbounded l at fixed a,b,
which is impossible. Ordinary integrality, not q-adic integrality, is
essential here.

## Cofinal difference orders over the odd fields

Let z_i=e_(s+i+1)-e_(s+i) and fix ell=5 or23. If z were eventually
linearly recurrent over F_ell, its finite state would make its residues
eventually periodic. Reduction modulo ell is injective on {-1,0,1},
so the integer differences themselves would be eventually periodic.
Their sum over a period must be zero because the partial sums are bounded
binary digits. The digits would then be eventually periodic, a contradiction.

For completeness, every non-eventually-recurrent sequence over a field
has unbounded nonsingular leading Hankel orders. If its first nonzero
entry is z_j, its first normal order is j+1, by the anti-triangular
matrix. At a normal order d, fit the unique order-d recurrence to the
first 2d terms. Let m>=2d be the first discrepancy; it exists. Put
D=m-d+1. In the D-by-D Hankel matrix replace row i>=d, in descending
order, by that row minus the fitted combination of earlier rows. The
bottom-left block vanishes and the bottom-right block is anti-triangular
with nonzero first discrepancy on its anti-diagonal. Its top-left block
is the original nonsingular d-by-d matrix. Hence D is a larger normal
order. The same operation makes row d zero at every intervening order.
This constructs cofinal normal orders without a uniform bound in s.

## Determinant and native guard

Let H_(r,j)=e_(s+r+j), 0<=r<=k and0<=j<k. Subtract row r-1 from row r
in descending r order in [H|1], then expand along the last column:

    det[H|1]=(-1)^k det(z_(i+j))_(i,j<k).

Let M_r=(-1)^(r+k)det(H with row r removed), G=gcd_r M_r>0.
The signed cofactor row M annihilates H and sum M_r=det[H|1]. When
the determinant is a unit modulo ell, G and sum M_r are both units.
The primitive row lambda=M/G has sum lambda_r a unit modulo ell.
Since every state is106 modulo115 and106 is a unit modulo5 and23,

    Phi=sum lambda_r y_(s+r) !=0 mod ell.

Iterating the recurrence for the k zero convolutions gives
q^k Phi_k=p^k Phi, where Phi_k is integral. Coprimality gives
q^k divides Phi. Consequently q^k<=|Phi|<=sum |lambda_r|y_(s+r).
This is a necessary lower price, not the missing upper estimate.

More generally, if [H|1] has full column rank modulo ell at any R>=k,
choose a unit (k+1)-row minor and use its cofactors, padded by zeros.
This gives the same guard. A sufficient finite condition is that the
linear complexity of the first R+1 digits modulo ell exceed k: a column
dependence of [H|1], subtracted at adjacent starts, would give the
nonzero recurrence polynomial (X-1)W of degree at most k. This finite
condition does not assert synchronization with other native conditions.

## Full original refund and the exact failure of the stronger inference

For y0=(aN+b)/h, define C_j=q^j y_j-p^j y0 and
alpha=sum lambda_r p^r q^(R-r). The complete pair is

    (a_o,b_o)=(a p^s alpha,
      b p^s alpha+h sum lambda_r C_(s+r) q^(R-r)),
    a_o N+b_o=h q^(s+R) Phi.

Divide both coefficients by their entire gcd g. The guaranteed dyadic
conductor is (s+R+k)v2(q)+v2(h)-v2(g). Guarding Phi modulo an odd
prime does not justify dropping v2(g).

For word01 at s=0,R=k=1, the native chart is(a,b,h)=(115,251,36),
N=572071 and the states are(1827456,3469311,6586271). Here lambda=(1,0),
the difference determinant is1, and the original pair is(14720,32128).
Its gcd is128; its primitive pair is(115,251) and primitive value is
65788416, of valuation9. The ambient conductor16 loses seven bits.
The reversed contact polynomial is Q=X, so even ordinary Padé
normalization Q(0)=1 is not supplied by this guard.

The other two native charts have zero constant residue modulo p-q and
do not inherit this nonzero residue argument. Signed fixed points0,-1
fail positivity. The 3x-1 cycles fail the positive-carry chart; the5x+1
cycles have full multiplier125/128<1. The infinite positive3/2 control
is compatible with nonperiodicity and cofinality; neither is an exclusion.
