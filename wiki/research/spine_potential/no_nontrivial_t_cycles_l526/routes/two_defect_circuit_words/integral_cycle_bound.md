---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound
title: An integral entrance bound for any fixed number of defects
desc: |
  Independently reviewed bound K < 11(64/25)^r(10+14 log2 K) for an actual
  positive cycle with r exceptional circuits, uniform in every run and
  circuit parameter. It gives a finite parameter reduction for each r
  and, using Hercher's qualified published all-m floor, exclusion through
  seventeen defects. The unrestricted defect count remains open.
tags: []
sources: []
created: 2026-10-20T02:02:21Z
updated: 2026-11-29T08:26:14Z
---

# An integral entrance bound for any fixed number of defects

***

**Standing.** The complete argument has a whole-conclusion independent
review and a separate **pass** grade, examined on 2026-10-20 by an
independent reviewer and contract grader using gpt-6-astra in distinct
fresh contexts. The [retained verification package](evidence/verify/integral_cycle_bound/_index.md)
records the exact scopes, proofs, inputs and independence limitations.
The height bound and finite reduction use L328 and inherit its explicit
published Rhin-source qualification. The seventeen-defect corollary is
**conditional on a published computation**. Its examined route uses
Hercher's all-cycle floor, whose underlying source computation and cited
earlier proofs were not audited. Its second route, through the `2^68`
verification floor and L80(iii), is not part of the examined text and
has no independent review; it adds an alternative input to the
corollary and changes no other statement, proof, code or input. There is
no unrestricted-defect or full-cycle exclusion and no claim ID is
allocated. The mathematical result is credited to Plasma AI.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch|cyclic
Wronskian bounds]] give more than the target requires when they exclude
Wronskian divisibility. Here the antecedent is an actual integral cycle
quotient. Its entrance depth gives `2^k_i <= x_i+1`, removing the conductor
factor in the weaker bound `2^k_i <= |D|(x_i+1)`. This distinction removes
the need for a lower bound on the total number of repeated circuits.

## Statement and conventions

A circuit `C=(k,h)`, with `k,h>=1`, is the exponent word
`(1^{k-1},h+1)`. For a word `z=(e_0,...,e_(K-1))`, define

```
A(z)=sum e_i,  E_i=sum_(j<i) e_j,
rho(z)=sum_(i<K) 3^{K-1-i}2^{E_i},  D(z)=2^{A(z)}-3^K.
```

Fix any integer `r>=1` and write

```
w=C_0 C^{s_0} ... C_(r-1) C^{s_(r-1)},
C=(k,h), C_i=(k_i,h_i)!=C, s_i>=0,
n=sum s_i>=1, S=sum k_i, K=nk+S, A=A(w), Delta=2^A-3^K>0.
```

The defects may equal each other. Every circuit parameter and run length is
unbounded. Suppose `Delta | rho(w)`. The candidate theorem is

```
K < 11 (64/25)^r (10+14 log2 K).                     (G)
```

In particular `K<2^{2r+11}` and `A<2K`, so every fixed `r` has an explicit
finite parameter reduction. This is not a completed search of those finite
sets. For `1<=r<=17`, (G) forces `K<2^36`; the qualified published floor
then excludes every integral quotient in this family.

Use the following abbreviations throughout:

```
a=k+h, N=2^a, T=3^k, b=2^k, D=N-T, b0=N-b, rho_C=T-b,
p=T/N, N_i=2^(k_i+h_i), T_i=3^k_i, p_i=T_i/N_i,
c_i=1-2^(-h_i), B=2^A/Delta,
alpha=log2 3, beta=alpha-1, u=8/5, L=10+14 log2 K,
lambda=log2 r, U=2L+lambda,
H_r=sum_(j=0)^(r-1) u^j, J_r=sum_(j=0)^(r-1) u^(2j).
```

Here `3/2<alpha<u`, `0<beta<3/5`, and
`product_i(p_i p^{s_i})=1-1/B<1`.

## Integer entrances, width and transfer

The integer `x=rho(w)/Delta` is positive. Iterating the prescribed affine
steps `(3z+1)/2^e` returns it to itself. All intermediate values are positive
dyadic rationals. Once one had negative 2-adic valuation, every subsequent
step would lower that valuation, preventing return to `x`. Thus every
intermediate value is integral; an even one would make the next nonintegral.
Every value is therefore odd, and each exponent is the exact valuation of
`3z+1`. This proves the sufficiency bridge used here directly.

At an entrance with circuit `(k_i,h_i)`, the first `k_i-1` shortcut odd
steps remain odd and the next shortcut odd step is followed by an even
value. Since an odd shortcut step multiplies `z+1` by `3/2`, this says
exactly `v_2(x_i+1)=k_i`. Consequently, with `y_i=x_i+1`,

```
2^k_i <= y_i,  p_i <= y_i^beta/2.                    (1)
```

At every entrance to `C` the same argument gives `y>=2^k`. A circuit acts
in this coordinate by `y -> p_i y+c_i`.

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
two-sided effective logarithmic separation]] at both `(A,K)` and `(a,k)`.
For `delta=|a-alpha*k|`, its statement gives
`delta>1/(360 k^{133/10})`. Using `ln 2>1/2` and
`1/(1-exp(-v))<=1+1/v` for `v>0`, define

```
tau=max(N,T)/|N-T|=1/(1-2^(-delta))
   <1+720 k^(133/10)<1024 k^14.
```

Thus `log2 tau<L`, as well as `log2 B<L` by the same argument at `(A,K)`.
This consumes the effective-measure statement, not its separately qualified
continued-fraction converse. L328's tier does not independently verify
Rhin's published source proof; that source qualification is inherited.

For clarity, the needed Wronskian facts are derived here. Put
`W(C,z)=D rho(z)-rho_C D(z)`. Concatenation gives

```
W(C,uv)=3^|v| W(C,u)+2^{A(u)} W(C,v).
```

For a defect circuit its pair Wronskian is

```
W(C,C_i)=b0 T_i-D 2^k_i-rho_C N_i.
```

It is nonzero: its 2-adic valuation is `min(k,k_i)` when `k!=k_i`, and
`k+min(h,h_i)` when `k=k_i` (then `h!=h_i`). In both cases the valuation
is at most `k_i+h_i`. In the composite expansion beginning at `C_i`, every
later nonzero summand has valuation greater than `k_i+h_i`, whereas the
first has the pair's valuation. Repeated copies of `C` contribute zero.
Hence the whole composite Wronskian is nonzero.

Let `ell_i=s_(i-1)`, with indices taken cyclically, and remove the trailing
`C^{ell_i}` from the reading beginning at `C_i`, leaving `v_i`. Write
`W_i=W(C,v_i)`. Geometric summation, including `ell_i=0`, gives

```
D x_i=rho_C+T^ell_i j_i,
D y_i=b0+T^ell_i j_i,  j_i=W_i/Delta.                (2)
```

The integral quotient at every rotation makes `Delta | W_i`: first the
Wronskian of the whole rotated word is divisible, then remove the factor
`T^ell_i`, which is coprime to `Delta`. Thus every `j_i` is a nonzero
integer. These statements do not assume L717 or the two-defect theorem.

One normalization will be used twice. For positive numbers with product
less than one, some cyclic reading has every proper backward partial
product at most one. Take logarithms and choose a smallest partial sum
among the positions before the final term. A nonwrapped backward segment
is a difference from this minimum; a wrapped one also adds the negative
total. Both are nonpositive. The corresponding suffix sum, including its
empty product, is at most `r`.

## Positive repeated conductor

Suppose `D>0`. Then `p<1` and `bplus=b0/D` satisfies `1<bplus<tau`.
The block `C_i C^{s_i}` has the affine action

```
y_(i+1)=q_i y_i+e_i,
q_i=p_i p^s_i,
e_i=c_i p^s_i+bplus(1-p^s_i),  0<e_i<bplus.
```

Normalize the `q_i` cyclically. Solving the affine return at that reading
gives `y_0<rB bplus`. Put `Z_i=max(4,bplus,y_i)`. Then
`log2 Z_0<U`, including the case in which the maximum is 4. From (1),

```
y_(i+1)<y_i^alpha/2+bplus<Z_i^alpha,
Z_(i+1)<Z_i^alpha<Z_i^u.
```

The strict middle inequality follows from `Z_i>=4` and `alpha>3/2`,
which give `Z_i<Z_i^alpha/2`. Summing depths yields

```
S<H_r U.                                           (3)
```

Some `s_i` is positive. Immediately after its defect, the entrance to `C`
has value `p_i y_i+c_i<Z_i^alpha` and is at least `2^k`. As `i<=r-1`,

```
k<u^r U.                                           (4)
```

Choose a longest run `t=max s_i>=1`, and start the cyclic reading just
after it. The integer `j` in (2) is positive: otherwise
`Dx<=rho_C-T^t<0`. Each pair Wronskian is less than `b0 T_i`. Insert
these upper bounds into the composite expansion, divide by `Delta`, and
discard internal factors `p^{s_i}<=1`. The suffixes contain successively
one through `r` defect slopes, so `p_i<=2^{beta k_i}/2` gives

```
1<=j<B N^(1-t) sum_(j=0)^(r-1) product_(i=j)^(r-1) p_i
     <B N^(1-t) 2^(beta S).
```

The last strict inequality uses `sum_(j=1)^r 2^(-j)<1`. Therefore
`(t-1)a<log2 B+beta S`. Since `n<=rt` and `k<=a`, including `t=1`,

```
K<r k+r L+(1+r beta)S
 <(2r u^r+H_r-r)U+rL.                              (P)
```

The final coefficient uses `(u-1)H_r=u^r-1`.

## Negative repeated conductor: the first nonempty run

Suppose `D<0`. Then `p>1`, `k>=2` and `T>=9`. Define

```
u_i=p_i p^ell_i, P=product_i u_i=1-1/B,
F_i=1+u_(i-1)+u_(i-1)u_(i-2)+...+
    product_(j=1)^(r-1) u_(i-j),
R_i=BT F_i, Q_i=R_i/(T-N), tau=T/(T-N).
```

For `r=1`, the suffix sum is 1. Its recurrences are exact:

```
F_(i+1)=1+u_i F_i-P,
R_(i+1)=T+u_i R_i,
Q_(i+1)=tau+u_i Q_i.                                (5)
```

The constant in the second line is `T`, since `BT(1-P)=T`.
Normalization supplies a reading with `F_0<=r` and `Q_0<=rB tau`.

All `j_i` in (2) are negative, because `D x_i<0<rho_C`; write
`l_i=-j_i>=1`. The pair identity gives

```
-W(C,C_j)=rho_C N_j+D 2^k_j-b0 T_j<T N_j.
```

In the composite expansion divided by `Delta`, the suffixes following a
defect pair are exactly the backward products in `F_i`. The final
repeated run has been removed. It follows that

```
1<=l_i<R_i/N^ell_i,     N^ell_i<R_i,
2^k_i<=|D|y_i=T^ell_i l_i-b0<R_i p^ell_i,
y_i<Q_i p^ell_i.                                   (6)
```

Now let `q` be the first index from this normalized reading with
`ell_q>0`. It exists, with `0<=q<=r-1`. For `i<q`, the run is empty,
so the actual integer depth gives `2^k_i<=y_i<Q_i`. With
`Z_i=max(4,Q_i)`, (5) and `Q_i>=B tau>tau` give

```
Q_(i+1)<tau+Q_i^alpha/2<Z_i^alpha,
Z_(i+1)<Z_i^u,    log2 Z_0<U.
```

Let `y_start` be the actual entrance to the run preceding `C_q`.
It is at least `2^k`. Its exact evolution through that run is

```
y_q=p^ell_q y_start+(b0/(T-N))(p^ell_q-1)
   >p^ell_q 2^k.
```

Compare with the last line of (6). This proves the new bound

```
2^k<Q_q,   k<u^q U.                                (7)
```

It also covers `q=0`. No hypothesis such as `n>=92-r` is used.

## Pay for the initial empty runs only once

For an empty preceding run, (6) gives `p_i<R_i^beta/2`, and hence
`R_(i+1)<T+R_i^alpha/2<R_i^alpha<R_i^u`. For an arbitrary run put

```
delta=log_N p=(alpha k-a)/a>0,
gamma=alpha(1+delta)=alpha^2 k/a,  alpha<gamma<alpha^2<u^2.
```

By (6), `p^ell_i<R_i^delta`. Consequently

```
u_i<(1/2)R_i^beta p^(alpha ell_i)<(1/2)R_i^(gamma-1),
R_(i+1)<T+R_i^gamma/2<R_i^gamma<R_i^(u^2).
```

Both absorptions are strict because `R_i>=BT>9` and the relevant exponent
is greater than `3/2`. The first `q` transitions have the smaller exponent
`u`. Therefore, writing

```
H_(r,q)=sum_(j=0)^q u^j+
        sum_(j=q+1)^(r-1) u^q(u^2)^(j-q),
```

gives

```
sum_i log2 R_i < H_(r,q)(L+lambda+u k),
H_(r,q)<=J_r,   u^(q+1)H_(r,q)<=u^r H_r.             (8)
```

For the last inequality, after multiplication the term indexed by `j`
has exponent `q+1+j` when `j<=q`, or `2j+1` when `j>q`. Each is at most
`r+j`. This includes `q=0`, `q=r-1` and `r=1`; an empty sum is zero.

Sum the run and depth inequalities in (6):

```
na<sum_i log2 R_i,
S<(alpha k/a) sum_i log2 R_i,
K<(1+alpha)(k/a) sum_i log2 R_i.
```

Since `k/a<1`, inserting (7) and (8) gives

```
K<(1+u)(J_r(L+lambda)+u^r H_r U).                    (N)
```

The initial empty runs thus enlarge (7) but cost only `u`, not `u^2`, in
(8). Charging them at the larger exponent in both places is unnecessary.

## General bound and finite reduction

Since `r<=K`, we have `lambda<L/14` and `U<(29/14)L`. Also

```
H_r<u^r/(u-1), J_r<(u^2)^r/(u^2-1), r<=u^r.
```

The integer inequality `r<=u^r` holds at 1 and 2, and then propagates
because `(r+1)/r<=3/2<u`. In (P), the coefficient of `U` is less than
`(11/3)(u^2)^r`, and `r<=(u^2)^r`. The resulting coefficient of
`(u^2)^r L` is `361/42<11`. In (N) that coefficient is

```
(13/5)((15/14)/(39/25)+(29/14)/(3/5))=226/21<11.
```

This proves (G) for both signs and every `r>=1`.

An explicit, deliberately coarse consequence is `K<M_r=2^{2r+11}`.
At `r=1`,

```
11(64/25)(10+14 log2 M_1)=(704/25)*192<8192=M_1.
```

When `r` increases by one, `M_r` is multiplied by 4, whereas this upper
bound at `M_r` is multiplied by
`(64/25)(192+28r)/(164+28r)<= (64/25)(220/192)<4`.
Thus it remains smaller than `M_r` for every `r`. For `K>=M_r`, the
derivative of the right side of (G) is at most
`28*11(64/25)^r/K<1`, since its endpoint comparison already has the
larger factor `10+14 log2 M_r>=192`. Hence (G) forces `K<M_r`.

Every odd orbit value is at least 1. Multiplying its exact affine steps
gives `2^A=product_i(3+1/x_i)<=4^K`, with equality only when all values
are 1. Such a word would have only circuit `(1,1)`, contrary to the
presence of `C` and a different defect. Thus `A<2K`. Together with the
bound on `K`, this bounds every `k_i,h_i,k,h,s_i` for each fixed `r`.
This supplies a finite decision procedure, not an executed enumeration or
an exclusion for every fixed `r`.

## Seventeen defects and the published cycle floor

For `r<=17`, exact arithmetic gives

```
11(64/25)^17<95823515,
95823515*(10+14*36)=49253286710<2^36=68719476736,
28*95823515=2683058420<2^36.
```

The last inequality makes the same left-minus-right comparison increasing
for `K>=2^36`. Thus (G) forces `K<2^36` throughout this range of `r`.

The quotient's genuine odd orbit is nontrivial by the distinct-circuit
condition. Its traversal has `K` odd steps; its minimal period has at most
`K` odd members. **Hercher, Corollary 24, Table 1, final all-m row,
printed page 16 of the JIS version**, gives more than `7.20*10^10` odd
members for every nontrivial cycle. Since `2^36<7.20*10^10`, this is a
contradiction. No restriction on the number of local minima is required.

[[../library/hercher_2023_no_mcycles_91/_index|The Hercher card]] records
this statement as claims checked, with its cited proof and computational
inputs unverified. The journal's Definition 4 uses `695*2^60`, whereas
the held arXiv v3 uses `704*2^60`; the consumed all-m row agrees. The
printed proof attributes that row to earlier m-independent results and
the published verification floor. It does not derive it from Theorem 21
or Corollary 19. The present argument uses neither the conditional raised
floor of L4, Corollary 29, nor a `2^71` verification premise. This source
reliance is part of the candidate corollary, not part of (G).

A second route reaches the same contradiction without Hercher's table.
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9 states the
verified floor that every n<=2^68 reaches 1]], from the descent that
Barina's 2020 computation reports below `2^68` and L9's own bridging
steps. Every value on the quotient's nontrivial orbit therefore exceeds
`2^68`. For the traversal itself,
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3's positive-cycle
bound (ii)]] gives `0<A ln 2-K ln 3<K/(3*2^68)`, and
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80(iii)
computes the least K for which some A satisfies it]]: `72057431991`,
certified by L80's own evidence. Since `2^36<72057431991`, this is again
a contradiction, with no minimal-period step and no use of Hercher's
paper. The route rests on the cited, not rerun, `2^68` computation, on L9
(tier 1) for the floor, and on L3 and L80, both author-recorded at tier 0.

## Why magnitude refinement alone lost the entrance condition

An explicit family distinguishes the stronger target hypothesis from its
relaxation. For even `k` tending to infinity take

```
C=(k,1), ell=(0,1,3,9,23,50), n=86, r=6,
(k_0,...,k_5)=k*(3/2,3,13/2,15,75/2,2),
K=(303/2)k, A=ceil(alpha K),
(h_0,...,h_5)=(1,1,1,1,1,A-K-91).
```

These are valid parameters with `Delta>0` for all sufficiently large even
`k`, and `m=n+r=92`. L328 gives `log2 B=O(log k)`. For the first five
slopes `u_i`, their logarithms divided by `k` tend to
`beta*(3/2,4,19/2,24,121/2)`. The last tends to `-199 beta/2`.
All proper backward products at reading 0 therefore tend to zero, and
directly from the suffix sums

```
lim_(k->infinity) (log2 R_i)/k
 =alpha+beta*(0,3/2,11/2,15,39,199/2)_i.
```

Each limit exceeds `ell_i+1`; after adding `beta ell_i`, it exceeds
`k_i/k`. These strict comparisons already follow from `alpha>79/50`.
Hence eventually every valuation-strengthened magnitude inequality

```
2^k N^ell_i<R_i,  2^k_i<R_i p^ell_i
```

holds on this unbounded family. Nevertheless `y_0<Q_0<=6B tau` eventually,
which is polynomial in `k`, while an actual integral entrance would require
`y_0>=2^{3k/2}`. The family violates that requirement. Exact checks at
`k=200,400` illustrate both comparisons; the limiting argument proves
the eventual statement. No divisibility or integer cycle is asserted.

The failed approach was to refine only the magnitudes of the integer
Wronskians, even retaining valuations and the joint slope product. This
family shows why that relaxation does not recover the target hypothesis.
The repair is to keep actual entrance integrality before propagating
heights. It does not obstruct methods that retain additional arithmetic.

## Evidence, remaining gap and next use

The route's `evidence/main.py` also runs `evidence/integral_cycle.py`.
That module reconstructs small cyclic fixed points from literal exponent
words, tests both normalized affine systems and the exact recurrences,
and constructs finite positive integer orbit segments with prescribed
circuits to test entrance depths and repeated-run growth. It checks the
mixed-exponent comparisons, endpoint constants and the two relaxation
witnesses by exact arithmetic, with mutations for the recurrence constant,
extra depth and the unsupported numerical extension to eighteen defects.
It does not enumerate nontrivial positive cycles, prove the infinite
inequalities by sampling, or verify the source computation behind the floor.

The hardest remaining link is the exponential dependence on `r`, not a
missing bound on a run length or circuit depth. For `r>=18`, the finite
reduction alone does not exclude the remaining parameters. For unrestricted
`r`, even the derived necessary condition
`r>log_(64/25)(K/(11(10+14 log2 K)))` permits `r` to grow with `K`.
It supplies no structural upper bound on the number of defects in a general
cycle. Extending the fixed-count exclusion by a single numerical rung
does not address that gap.

A further attack must retain arithmetic that the scalar height iteration
discards, or supply a restriction on actual circuit itineraries strong
enough to compose with (G). Neither is supplied here.
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/_index|An attempt to remove the factor `(64/25)^r` is recorded on its own page]]:
it failed its own test, on non-integral tower words that meet every
integrality input of this proof through `r = 8`. The earlier
Wronskian exclusion through three defects remains a separate, stronger
statement at its own antecedent. The [whole-conclusion review and passing grade](evidence/verify/integral_cycle_bound/_index.md)
cover (G), the finite reduction and the seventeen-defect corollary with
the published-premise qualifications retained. The unrestricted-defect
gap above remains open.
