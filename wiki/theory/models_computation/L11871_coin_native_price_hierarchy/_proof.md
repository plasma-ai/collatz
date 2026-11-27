---
name: theory/models_computation/L11871_coin_native_price_hierarchy/_proof
desc: "Explicit no-00 coin-product words have near-maximal native source floors and an order-s certificate that eventually beats every lower-order mixed-filter window price inside the same word; proof."
tags: []
sources: []
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:06:49Z
---

# theory/models_computation/L11871_coin_native_price_hierarchy/_proof

***

**Standing.** Author-recorded, with no independent verification.

## Unique representations before the first collision

Work first with the unscaled coins a_i. If a represented value N is
less than t(t^s+1), each nonzero-index coin count is less than t,
because every such coin is at least t^s+1. Reducing modulo t^s,
the counts of a_1,...,a_s are exactly the base-t digits of N mod t^s.
They are unique; the count of a_0 is then determined. At N=t(t^s+1)
the two representations are

    t a_1=(t-1)a_0+a_2       if s>=2,
    t a_1=(t+1)a_0           if s=1.

There are exactly two: if an a_1 count is t, no other coin fits; if
all nonzero-index counts are below t, the base-t argument again gives
one representation. Any a_i count at least t for i>=2 already exceeds
N. Scaling by two proves f_n in {0,1} for n<L and f_L=2.
All odd f_n vanish, so every odd digit e_n is one and e avoids 00.
The parameter domain gives m=L-S>=0.

## Full forward score and all lower-order separators

The positive polynomial p has degree H, mass product_i A_i and is
palindromic. Since p(z)F(z)=(1-z)^(-s-1), palindromy converts
coefficient convolution to the forward score

    (p*e)_j=p(1)-binom(j+H+s,s),       0<=j<L-H.

Every digit used is inside the given word. Its s-th forward difference
is -1. Thus c=(x-1)^s p has degree S-1 and constant output at
exactly the asserted m+1=L-S+1 starts, including both boundaries.

Now take any candidate lower-order window, starting at u>=0, with
constancy parameter ell>=H+1 and with its entire endpoint in e.
Use the row -p, padded with zeros to length ell. For every available
generator x^j(x-1)^q with q<=s-1, its product with the constancy
column equals

    -sum_(i=0)^H p_i Delta^(q+1)e_(u+i+j)
       =binom(u+j+H+s,s-q-1)>0.

The endpoint hypothesis includes the q+1 extra differences. These
strict products exclude every nonzero nonnegative mixture of the
columns. Therefore any constant-output lower-order filter contained
in e must have ell<=H. In particular, taking ell=H+1 and t large
rules out every proposed fixed ratio between endpoint and constancy
length, since L/(H+1) tends to infinity. Shorter constancy windows
are allowed; the following price bound accounts for all of them.

## Exact source cylinder and discharged root

Put rho=8/9. For any finite native word of length L, its positive
integer source has residue

    g=-(1/9) sum_(n<L) e_n rho^n             mod8^L.

This follows by iterating 8g'=9g+e. The finite generating identity

    sum_(n<L)e_n z^n = 1/(1-z)-F(z)          mod z^L

may be evaluated at rho modulo 8^L: every denominator is odd.
It yields g=-1+J/P mod8^L, which is the stated cylinder.
Conversely that congruence is the unique residue of the entire word,
so it is sufficient as well as necessary for all its guards.

The sign of the rational template is fixed exactly. We have

    P/9^S=product_i(1-rho^(A_i))
          >=1-(s+1)rho^(2t^s)>1/9.

For the strict inequality, 2t^s>=8s; the sequence
(s+1)rho^(8s) decreases for s>=1, since its consecutive ratio is
at most (3/2)rho^8<1, and 2rho^8<8/9. Thus P>J.
For positive integer g, P(g+1)-J is a positive integer divisible by
8^L. This proves

    g>=(8^L+J)/P-1.

The exact filter state is consistent with that cylinder:

    8^(S-1)Z=P(g+1)-J,       Z=sum_j c_j g_j-1.

Here c(r)=P/8^(S-1). One direct way to identify the constant term
is to extend the formal template e_n=1-f_n beyond L. These coefficients
have polynomial growth, though they need not remain binary. The real
tail g_j^*=-(1/9)sum_(n>=0)e_(j+n)rho^n converges, obeys the same
affine recurrence, and begins at g_0^*=-1+J/P. The forward filtered
output is -1 at every start of this formal template. Absolute convergence
allows summing that identity, giving sum_j c_j g_j^*=1 and hence
Z^*=0. Subtracting the two affine trajectories proves the displayed
state identity on the finite binary prefix. No infinite binary integer
orbit is inferred from this formal real calculation.

The primitive derivative threshold also holds. The word begins with
zero followed by A_0-1 ones. Thus g_0=8K_0 and
8^(A_0-1)|(9K_0+1). Consequently

    K_0>=(8^(A_0-1)-1)/9>T_s.

For the last inequality use A_0>=8s and T_s<=16^s:
8^(8s-1)>9*16^s+1 for s>=1 (at s=1 this is immediate, and the
left side grows by 8^8 while the main right term grows by 16).
The threshold therefore concerns the actual source, at a fixed order.
The positivity conclusion of
[[theory/models_computation/L11867_sharp_native_difference_threshold/_index|L11867]]
therefore applies to every required s-th difference in the filter.

## Strict comparison with every lower-order in-word price

Let c be any nonzero integer member of the mixed cone of maximum
order s-1, with any start and complete endpoint inside e. The preceding
separator gives m'<=H. The integral normal form of
[[theory/models_computation/L11869_integral_mixed_difference_cone/_index|L11869]]
gives C=c(r)>=8^(-(s-1)). The exact-root price bound of
[[theory/models_computation/L11868_mixed_native_difference_price/_index|L11868]]
therefore bounds its local positive-state price by

    8^(m'+1)/C+8T_(s-1)<=8^(H+s)+8T_(s-1).

If the filter starts at v inside e, g_v=r^v(g+a_v), 0<=a_v<1.
Pulling the price back multiplies it by r^(-v) and subtracts a_v,
so it cannot increase this cap. Coefficient height, support, start and
constancy length are unrestricted within the stated endpoint. Filters
crossing outside e, or certificates of a different type, are not bounded
by this comparison.

For fixed s, S=O_s(t^s), L has order t^(s+1), and P<9^S. The
leading term of the new floor has logarithm at least

    3L-log2(9)S=3L-O_s(L^(s/(s+1))).

The logarithm of the lower-order cap is O_s(S). This proves eventual
strict superiority by an arbitrarily large factor. It is not asserted
at every allowed t: the finite case s=4,t=7 does not exceed the cap,
while s=4,t=11 does.

For arbitrary sufficiently large length k take the largest t with
L_t<=k and append ones. Survival of the extension implies survival of
the original prefix. Since L_(t+1)-L_t=O_s(t^s), the stated bound for
mu(h_k) follows. The universal cylinder bound mu<=8^k makes three
the largest possible leading coefficient for this alphabet. Exponential
hard-word existence alone was already elementary from constant words;
the additional result is the simultaneous lower-order price obstruction.

## Paying a late placement

Place the factor at u=18(H+s+1) in any complete native path. Because
r^18>8 and cap<2*8^(H+s), every lower-order price entirely inside
that factor has unrounded pullback less than 1/4. Rounding that bound
to an integer gives at most the trivial g_0>=1.
The new certificate gives

    g_0>=r^(-u)((8^L+J)/P-1)-1.

Its leading logarithm is 3L-log2(P)-u log2(r), still tending to
infinity with t. The exact correction is a_u=(8^u g_u-9^u g_0)/9^u;
subtracting one is only a conservative replacement for a_u. These are
prices for specified placements, not an occurrence theorem. The
evidence tests two placements on one 19500-digit positive source.
