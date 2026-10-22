---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy
desc: |
  Primitive reset quotients admit an exact weighted energy account.
  Keeping every reset leaves a core-height endpoint; eliminating the
  seed gives all-one-completion differences. Terminating integer pd
  families have unbounded residual products at fixed local contacts.
  The proposed energy transfer supplies no whole-H1 height saving.
tags: []
sources: []
created: 2026-10-20T22:52:00Z
updated: 2026-10-20T22:58:40Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reset_quotient_energy/evidence/_index|evidence/]]: Exact weighted reset identities, primitive content and signed
normalization controls, affine pair minors, and compact terminating
pd families with recomputed residual products.

***

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]]:
exclude a positive natural seed whose entire eventual pd tail satisfies H1.
The attempted operation combines a product of pair determinants with the
exact multiplicative reset cocycle. Its proposed height cancellation fails.
The retained identities and finite controls are author-recorded work by
Plasma AI; no H1 seed, keyhole conjunct, or Collatz horn is excluded.

## Primitive quotients and the actual H1 interface

Use the shortcut map `T(x)=(3x+1)/2` on odd integers and `x/2` on even
integers. At consecutive maximal odd-run starts write

```text
x_i=2^d_i m_i-1,                  m_i positive and odd,
2^B_i m_(i+1)=3^d_i m_i+k_i,      B_i=d_(i+1)+e_i,
k_i=2^e_i-1,                     d_i,e_i>=1.                 (R)
```

Here `e_i` is the exact intervening even-run length. All these are actual
integer states, not freely specified depths attached to rational states.
The final summand in (R) is the literal positive carrier. Put

```text
g_i=gcd(3^d_i m_i,k_i),    a_i=3^d_i m_i/g_i,
b_i=k_i/g_i,              u_i=b_i/a_i,
eta_i=v_3(a_i)=max(d_i+v_3(m_i)-v_3(k_i),0).                 (Q)
```

Then `a_i,b_i` are coprime positive odd integers, `g_i` divides
`m_(i+1)`, and

```text
a_i+b_i=2^B_i (m_(i+1)/g_i),
v_2(1+u_i)=B_i,
0<u_i<1/(2^d_(i+1)-1),
h(u_i)=log(a_i).                                            (C)
```

For the real inequality use `m_(i+1)>=1` in (R). The content is
`gcd(3^d_i m_i,k_i)`, not `gcd(m_i,k_i)`: the reset from `13` to `5`
has `(d,m,e,g,a,b)=(1,7,2,3,7,1)`. The latter gcd would be one.
The elementary valuation calculation gives `v_3(k_i)=0` for odd `e_i`
and `v_3(k_i)=1+v_3(e_i)` for even `e_i`.

On a natural H1 orbit,
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's attained score maximum]]
supplies unbounded actual pd times; H1 makes their depths tend to infinity.
Take the maximal odd runs containing a sequence of whole-future pd minima.
Their full depths are unbounded. Each run is finite, since its positive
integer start has finite `v_2(x+1)`. After discarding an initial run with
no predecessor, select incoming resets for which both `d_(i+1)` and `B_i`
strictly increase. This gives distinct rational points with

```text
u_i -> 0 in R,           u_i -> -1 in Q_2.                  (H)
```

The incoming run starts need not themselves be the whole-future minimum
records. H1 supplies neither increasing preceding depths `d_i`, increasing
`eta_i`, nor increasing depth at every maximal run.

The lack of ternary contact is concrete. For every `r>=1`, put
`D=6r+1`, `m=(2^(D+1)-1)/3` and `n=2m-1`. Then

```text
n -> 2(2^D-1) -> 2^D-1,
(d,e,D,m')=(1,1,D,1),     (a,b)=(2^(D+1)-1,1),    eta=1.
```

The entry `2^D-1` is pd against its entire future: L825's score envelope
is `2^(3d(T^j x)-2j)<=(x+1)^3(27/32)^j<=2^(3D)` there.
This family gives actual arbitrarily deep pd entries with fixed ternary
contact. It is not one infinite H1 orbit or a whole-future minimum chain.

## Source fit and its missing input

Fili and Petsche, *Energy integrals over local fields and global height
bounds*, manuscript dated October 11, 2014, Corollary 2 on page 3,
applies to finite subsets of `P^1(L)` of growing cardinality, with `L`
a non-complex locally compact field. Its energy uses the max-norm
projective kernel. With the usual real absolute value and `|p|_p=1/p`,
the distinct points in (H) fit the local theorem for `R`, `Q_2` and `Q_3`.
The theorem gives a limiting lower energy
bound; equidistribution requires convergence to the minimum. Theorem 1
gives the `Q_p` minimum `p log(p)/(p^2-1)`.
[Primary manuscript](https://math.okstate.edu/people/fili/EIOLF8.pdf).

The proof of Theorem 9 on pages 11–12 uses Galois conjugates of
bounded-height algebraic numbers and forces their degrees to grow. An orbit set
cannot replace that conjugate set. The kernel and Theorem 1 statement,
Corollary 2 and its proof on pages 10–11, and Theorem 9 and its proof were
inspected. The local minimization proofs and their external inputs are
not reconstructed here. None is needed for the elementary identities below.

In fact (H) forces both the real and binary off-diagonal energies to
infinity: for any fixed depth cutoff, all sufficiently late pairs meet
that cutoff, and their proportion tends to one. Also
`a_i>2^(B_i-1)` by (C). The source's lower height bounds are compatible
with these heights tending to infinity; they supply no upper budget.

## The weighted integer operation and the full cocycle

Take a finite segment of consecutive resets `0,...,R-1`. Select distinct
quotients and nonnegative integer pair weights `w_ij`, not all zero;
weights on pairs of equal points must be zero. Every pair sum and product
below is restricted to positive-weight pairs. Define

```text
Delta_ij=b_i a_j-b_j a_i,
h_i=sum_(j!=i) w_ij,               H=sum_i h_i=2 sum_(i<j) w_ij,
P=product_i a_i^h_i,
Gamma=product_(i<j) |Delta_ij|^w_ij,
V_p=sum_(i<j) w_ij v_p(Delta_ij),
U=Gamma/(2^V_2 3^V_3).                                      (E)
```

`U` is a positive integer coprime to 6. Primitivity gives
`delta_p(u_i,u_j)=|Delta_ij|_p`; since `0<u_i<1`, the real distance is
`|Delta_ij|/(a_i a_j)`. The product formula is therefore exactly

```text
product_(i<j) delta_infinity(u_i,u_j)^w_ij = Gamma/P,
sum_v sum_(i<j) w_ij[-log delta_v(u_i,u_j)] = log P.          (PF)
```

For an unweighted set of `N` points this is
`sum_v D_v=(2/N)sum_i h(u_i)`. The contribution of primes other than
2 and 3 is `log U`, with a positive sign. It is not a saving.
The contacts give

```text
v_2(Delta_ij)>=min(B_i,B_j),
v_3(Delta_ij)>=min(eta_i,eta_j),
|u_i-u_j|<1/(2^min(d_(i+1),d_(j+1))-1).                     (L)
```

The binary inequality is equality for unequal `B_i,B_j`. Multiplying
these pair bounds is valid, but supplies no extra collective gain.

The nonlocal attempt is to remove `log m_i` from the right side of (PF)
using all reset equations. Write

```text
rho_r=m_(r+1)/m_r=3^d_r (1+u_r)/2^B_r,
sigma_r=sum_(i>r) h_i,       tau_r=sum_(i<=r) h_i.
```

Exact substitution, followed by exchanging two finite sums, gives

```text
product_i m_i^h_i
  =m_0^H product_(r=0)^(R-1) rho_r^sigma_r
  =m_R^H product_(r=0)^(R-1) rho_r^(-tau_r),                (W)

P=m_0^H product_i (3^d_i/g_i)^h_i
          product_(r=0)^(R-1) [3^d_r(1+u_r)/2^B_r]^sigma_r.
```

This is the complete weighted telescope. A selected point may have
`h_i=0`, but intervening resets with `sigma_r>0` still contribute.
For example the first two resets from `27` have core ratios `1/7`
and `61`; omitting the second changes the actual ratio `61/7` to `1/7`.

All `sigma_r` are nonnegative. The positive factors `1+u_r` cannot be
discarded in an upper bound. Moving to the other endpoint leaves
`m_R^H`; it does not cancel the height. Content factors remain exact
in (W), and no estimate paying them or either endpoint from H1 is proved.
Signed pair weights would also require a new local inequality: the
positive-weight contact lower bounds do not survive subtraction.

Thus the cocycle identity alone does not provide the proposed height
budget. The following integer family tests that failure on complete
finite pd configurations, including its residual contribution `U`.

## Exact terminal controls for the collective comparison

Fix any `N>=2` and `d_0>=1`, and set `d_i=d_0+i` for `0<=i<=N`.
Let

```text
v=1^d_0 0 1^d_1 0 ... 0 1^d_N,
L=length(v),       O=sum_i d_i,       C=C_v.
```

The last one makes `C` a unit modulo 3. Since 2 generates the units
modulo `3^(O+1)`, choose arbitrarily large `H_0` in the progression

```text
2^H_0=C (mod 3^(O+1)),     H_0>L,     2^H_0>C,
n=(2^H_0-C)/3^O.                                           (T)
```

These are positive integers divisible by 3. The
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|terminal-completion branch argument]]
proves their full word is `v 0^(H_0-L) (10)^infinity`, including every
branch guard. At successive run starts the score `3d-2t` changes by
`3-2(d_i+1)=1-2d_i<0`; inside a run it decreases by five at each
step. Zero positions and the eventual trivial-cycle scores cannot beat
any preceding run-start score. Every specified run start is therefore
pd against its entire future.

Use the `N` quotients entering runs `1,...,N`. They satisfy

```text
e_i=1,       g_i=b_i=1,       eta_i=d_i,       B_i=d_(i+1)+1,
v_2(a_j-a_i)=B_i,            v_3(a_j-a_i)=d_i   (i<j).       (F)
```

Indeed `m_0` is a ternary unit by (T), and each gap of one makes the
next core a ternary unit by (R). Both contact depths strictly increase.

To calculate the residual product, let `t_i` be the time of run `i`,
and `O_(t_i),C_(t_i)` its prefix one-count and carry. Then

```text
lambda_i=3^(O_(t_i)+d_i)/2^(t_i+d_i),
zeta_i=(C_(t_i)+2^t_i)/3^O_(t_i),
a_i=lambda_i(n+zeta_i).                                    (A)
```

The slopes `lambda_i` are distinct: their binary valuations are
`-(t_i+d_i)`, the negatives of distinct odd-run exit times. Every
`a_j-a_i` is therefore a nonconstant affine function of the same seed
`n`, not an independent random quantity.

For these fixed depths let `M=N(N-1)/2`. Equations (F) and (A) prove,
as (T) makes `n` unbounded,

```text
log U=M log n+O(1),
log P=2M log n+O(1),
-log(product_(i<j) |u_i-u_j|)=M log n+O(1).                 (G)
```

The constants depend only on the fixed run word. More generally, with
fixed nonnegative weights, replace `M` by their sum. In particular
`U` has no upper bound depending only on this entire finite pd profile
or its exact binary and ternary contacts. In the unweighted case the
real energy and the energy outside `{2,3}` each grow as `log n+O(1)`;
together they account for the `2 log n+O(1)` height side. There is no
unpaid collective surplus here.

For the retained word with depths `1,2,3,4`, the progression has period
`118098` and permits `H_0=48910` and `167008`. The corresponding residual
products have `146665` and `500959` binary digits, with the same exact
contacts `V_2=10,V_3=4`. These values are recomputed from the compact
parameters, not taken from a success log.

The universal construction permits arbitrarily large `N` and `d_0`.
Nevertheless every member terminates and fails H1. Its pd positions
are not the whole-future minimum records of an H1 orbit. Taking longer
and deeper finite profiles changes the seed; it is no construction of
one infinite natural H1 tail. The family refutes the proposed
finite-profile supplier, not an as-yet unproved H1-specific height law.

## The attempted seed elimination and the decision

There is an exact normalization that removes the affine denominator in
(A). For an arbitrary fixed run word and its actual quotients, including
content, it is

```text
z_i=k_i/(lambda_i u_i)=n+zeta_i,
z_j-z_i=zeta_j-zeta_i.                                    (N)
```

The content cancels because `u_i=k_i/(3^d_i m_i)`. The `zeta_i` are
the negatives of the classical all-one-completion seeds. Thus this
repair returns to differences of those completions, rather than
providing a new seed-dependent pair quantity. For the formal signed
family `3x+c`, `c in {-1,1}`, the coordinate is `x+c` and (N) becomes
`z_i=n+c zeta_i`. Absolute values of its pair differences are unchanged
by `c -> -c` and are independent of the seed. Both signs admit actual
integer realizations of any fixed finite word after a sufficiently
large lift of its cylinder residue. This is a finite-word comparison,
not a negative-companion divergence counterexample.

Using only those differences loses the seed and the carrier's orientation.
Restoring the max-norm projective denominators restores their ordinary
height terms. An additional oriented domain or integer condition could
matter, but is an extra supplier, not supplied by this normalization.

The bounded construction therefore stops: the weighted reset telescope
retains an endpoint cost, the full finite-profile controls have
unbounded residual products, and the proposed seed cancellation returns
to completion differences. A larger table or another nonnegative
weighting of these same pairs does not change these formulas. This
rejects the stated transfer, not all adelic energy methods.

Reopening requires a new whole-H1 estimate controlling the endpoint and
residual products, or a different arithmetic functional with its integer
lower bound and upper budget both proved. No credible supplier of that
estimate is established here. It is not advertised as an easier renamed
version of positive-natural H1 exclusion. The combined sketch retains
that exclusion as open, alongside its separate smaller-merger and
auxiliary-polynomial investigations. This comparison supplies no positive
keyhole kill.

The (S)-consuming implication from H1 and eventual zero readings to a
natural seed and the (T)-consuming export toward L527 remain distinct.
Both signs of `2^A-3^K`, the permanent `{0,1}` fiber, `NatKR`/`EZ`
rather than L568's `Read`, and the full unbounded tail remain as in the
consuming sketch. L714 and every keyhole conjunct remain open.

The local evidence replays the weighted transport, literal integer
controls and compact terminal witnesses. It does not test an infinite
H1 statement, prove the potential-theory source, or confer independent
verification standing.
