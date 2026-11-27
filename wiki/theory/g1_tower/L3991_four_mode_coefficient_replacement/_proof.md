---
name: theory/g1_tower/L3991_four_mode_coefficient_replacement/_proof
desc: "Exact four-mode recurrence, weighted inverse replacement, Cramer window and ordinary-height bound."
tags: []
sources: []
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T07:45:00Z
---

# theory/g1_tower/L3991_four_mode_coefficient_replacement/_proof

***

The source, original head A_k(X)=27X+alpha_k and critical lambda are those of [[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981]]. All valuations in this proof are at three unless marked otherwise.

Write beta(k)=16k^2+37k, to avoid confusing this function with a matrix start b, and put

    H_k(X)=3^beta(k) (27X+alpha_k) / 2^(40 binom(k,2)),
    h_k(X)=H_k(X) / [(7/5)2^(77k+6)],
    h_0(X)=5(35+27X)/448.

The four modes below are exactly the last two complete original block deposits. Thus, for every k>=1,

    h_k(X)=m_k+delta_k h_(k-1)(X),                  (R4)
    delta_k=3^(32k+21)/2^(40k+37),
    m_k=1+D u^k+t v^k W_(k-1)(1+theta u^k),
    W_j=3-epsilon_j,
    u=3^6/2^10,       v=3^16/2^20,
    D=-17*3^13/(7*2^23),
    t=3^14/2^24,      theta=-17*3^10/(7*2^18).

**Standing: proved exact identity.** Subtract the head through 2(k-1) original blocks from the head through 2k, use E_(2j)=j+epsilon_j and E_(2j+1)=j+1, and collect the last even/odd c0,c1 terms. Their normalized sum is the displayed m_k. The ratio of consecutive normalizing factors on the old head is delta_k. This retains 35+27X at k=0; no original deposit or coefficient is dropped.

For an explicit intermediate expression, put e=epsilon_(k-1). Before dividing by (7/5)2^(77k+6), the two last block deposits are

    H_k^(4)=(1/5)[7*2^(77k+6)
      -17*2^(67k-17)*3^(6k+13)
      +7*2^(57k-18+e)*3^(16k+15-e)
      -17*2^(47k-36+e)*3^(22k+25-e)].

The identity 2^e 3^(1-e)=3-e converts the last two terms into the displayed W_(k-1) modes. The previous complete head is multiplied by 3^(32k+21)/2^(40k-40) before the additional factor 2^-77 in the h normalization, giving delta_k exactly.

In particular h_k(0) is a three-adic unit, by induction, and

    v3(h_k(0)-m_k)=32k+21,
    v3([X]h_k)=beta(k)+3>=32k+24.                 (RE)

These are coefficient bounds, not just values at X=0. Twenty rational complete heads reconstructed by the separate original block-sum code verify (R4) and both exact valuations. The literal modular word builder agrees with the same paired-block normalization.

## Coefficientwise replacement

For d>=1,b>=1 form

    M=(m_(b+i+j))_(0<=i,j<d),
    S=diag(3^(22i)),
    A=3^(-22b-24) S^-1 M S^-1.

If M is invertible, define its weighted inverse loss by

    mu(d,b)=max_(i,j) {-v3((M^-1)_ij)-22(b+i+j)-24}
           =-min_(i,j) v3((A^-1)_ij),             (MI)

with zero inverse entries omitted. The sufficient condition actually needed is

    mu(d,b)<10b-3.                               (SI)

**Proved, conditional on (SI):** the complete pencil has

    k3(D_(d,b))=-53d(b+d-1)+v3(det M),            (CP)

its constant coefficient attains k3, and every nonconstant coefficient has strictly larger three-valuation. This assertion concerns the entire polynomial in the original X.

Proof: let E(X)=(h_(b+i+j)(X)-m_(b+i+j)). By (RE), every coefficient of

    E'(X)=3^(-22b-24) S^-1 E(X) S^-1

has valuation at least 10(b+i+j)-3, hence at least 10b-3. Every coefficient of A^-1 E' then has positive valuation by (SI). Therefore

    det(A+E')/det A=det(I+A^-1 E')

has unit constant coefficient and all its nonconstant coefficients divisible by three. This proves the full coefficient assertion for det(h_(b+i+j)(X)). Finally

    lambda^binom(k,2) A_k(X)=K rho^k h_k(X),
    K=448/5, rho=2^77/3^53,

so the removed determinant factor has valuation -53d(b+d-1), giving (CP). No statement about the six-free gcd has been used.

### A wider explicit determinant window

Let e0(d,b) be the baseline in L3990, and set

    tau4(d,b)=v3(det M)-e0(d,b).

For d>=3, L3990's nonconsecutive-minor proof (M) applies also to M: its first two modes have ranks one and its residual entries have valuation at least 14+16k. Cramer's rule and that minor bound give

    mu(d,b)<=tau4(d,b)-6b-10.                    (CB)

Here is the minimization, so there is no implicit condition on inverse entries. For I and J obtained from {0,...,d-1} by deleting i and j respectively, the minimum of

    22(b+i+j)+24+L_b(I,J)

is at i=j=0. Increasing a deletion index costs successively 6, then 16, then 22 in the one-row expression. The minimum is

    22b+24+e0(d-1,b+2)=e0(d,b)+6b+10.

Consequently the explicit condition

    tau4(d,b)<16b+7                              (SW)

implies (SI) and hence (CP). **Standing: proved at this scope.** Unlike the omega3<10 condition, (SW) admits many singular W windows. It is still a condition on an actual nonzero four-mode determinant. It does not assign a finite valuation to a zero determinant.

The singular examples (d,b)=(6,5) and (10,8) have tau4=20 and 104 respectively; both satisfy (SW). Full original-polynomial reconstructions verify (CP), including the unique minimum at the constant coefficient and all original coefficient gcds.

### Finite exact certificates without rational inversion

Let L=22b+24+44(d-1) and B=3^L A. B is integral at three. If its Smith valuations are s_1<=...<=s_d, then

    mu=s_d-L,
    v3(det M)=sum_i s_i-22d(d-1).                (SC)

Indeed B=U diag(3^s_i) V over Z_3 with U,V unimodular. Multiplication by either unimodular matrix preserves the minimum valuation of the entries of a matrix. Hence the least valuation of B^-1 is -s_d. The determinant identity follows by restoring the diagonal factors.

These identities yield exact certificates at finite precision: least-valuation Gaussian pivots over Z/3^P are the Smith valuations as long as each is below P. One may divide the common pivot power from the entire remaining block and reduce the modulus accordingly. The row and column operations stay integral. P=L+1 decides inverse integrality; extra digits recover positive mu. A zero remaining block at that precision is a lower bound on the unresolved invariant, never a zero determinant assertion.

The executable evidence implements both versions, with and without shrinking the modulus. Eighty independent small integer Smith normal forms agree with both; six rational inverse cross-checks also agree. The two modular versions give the identical full Smith list at (128,129). [[theory/g1_tower/L3992_integral_four_mode_inverse/_index|L3992 records the false universal inverse-integrality assertion and its exact witnesses]].

## Scope and the remaining uniform input

The tempting stronger assertion

    mu(d,b)<=0 for all d,b                       (FALSE)

is false for the actual TM source. Exact certificates give

| d | b | L | Last two Smith valuations | mu | 10b-3-mu |
|---|---|---|---|---|---|
| 128 | 129 | 8450 | 8451,8454 | 4 | 1283 |
| 192 | 257 | 14082 | 14083,14086 | 4 | 2563 |

Thus an integral weighted inverse cannot be the universal lemma. These are counterexamples to that lemma, not to (SI), the replacement theorem, or L527. In particular (SI) still certifies complete coefficient replacement at both windows.

- All 245 windows with 3<=d<=24,1<=b<=33 and det W_(b-1,d-2)=0 have determinate complete-head and four-mode valuations, and they agree. There are no unresolved None==None comparisons.
- The (SI) certificate holds in every one of those 245 windows; 148 also satisfy the simpler (SW). The other 97 show that the inverse test improves on the cofactor estimate.
- Six exact rational inverse cross-checks agree with the modular Smith calculation. These finite agreements do not imply uniform inverse integrality.
- The digital-boundary certificates include (64,129), (96,129), (41,177), (24,34), (48,66), (128,1), the two counterexamples, and (127,1),(129,1),(130,1),(66,3). At the latter four starts the losses are -17,-16,-16,-28 respectively. All recorded exact losses satisfy (SI).
- The singular windows (16,17),(24,33),(48,65) have inverse certificates with mu=0, proving that every omitted coefficient is paid.

**Uniform (SI) standing: open, not refuted here.** Neither rank nor the last-mode valuation bounds the inverse. The stronger statement is false, so positive inverse loss must be tracked. A general Cramer/ordinary-height bound grows quadratically with d and b and does not imply the required linear-in-b bound. No unproved “uniform bounded loss” is used downstream.

### Why a finite-alphabet or gap-only proof fails

The same paired-block derivation works if the pair-defect sequence e_j is constant, with original block defects (e_j,1-e_j). Then W_j=3-e_j is constant and m_k is a sum of four geometric sequences. Its Hankel determinant is zero for every d>=5, whereas the complete heads in the following literal tests are nonzero:

| e_j | d | b | det M | Complete-head three-valuation |
|---|---|---|---|---|
| 0 | 5 | 1 | 0 | 294 |
| 0 | 6 | 3 | 0 | 740 |
| 1 | 5 | 1 | 0 | 292 |
| 1 | 6 | 3 | 0 | 738 |

Thus the entrywise separation of all earlier deposits, pair balance, and a finite defect alphabet do not imply four-mode replacement. The missing input must use extra TM structure, or a different truncation. These are explicit source-grammar counterexamples to the overgeneralization; they are not positive integer divergent orbits. The clean alternating source has its separate retained arithmetic argument.

## Dyadic moments and the Schur obstruction

There is an exact finite moment-state description; it must not be confused with closure of the inverse problem. Put t_j=(-1)^epsilon_j. For fixed b, the sequence m_(b+n) has four ordinary geometric modes with bases 1,u,v,uv and two signed modes z^n t_(n+s), z=v,uv, s=b-1, because W=(5+t_j)/2.

For a signed mode c z^n t_(n+s), its r-th binary decimation, r=0,1, is exactly

    c z^r (-1)^((s+r) mod 2) (z^2)^n
      t_(n+floor((s+r)/2)).                     (DS)

An ordinary mode becomes c z^r (z^2)^n. These identities prove closure of this parameterized six-mode moment family under decimation, not a finite fixed-nome scalar system. They are direct consequences of t_(2n)=t_n and t_(2n+1)=-t_n.

If E and O denote even and odd decimation and S a shift, even/odd permutation gives the exact Hankel block identity

    H_(2n)(m) -> [[H_n(Em), H_n(Om)],
                  [H_n(Om), H_n(SEm)]].         (DB)

Twelve exact rational block tests at b=1,2,5,17 and n=2,3,4 agree, along with all moment decimations through index 20.

The attempted proof of (SI) by taking a Schur complement and reapplying this same six-mode Hankel state is **false at its closure step**. Already at b=1,n=3,

    C=H_3(SEm)-H_3(Om) H_3(Em)^-1 H_3(Om)

has C_(0,2)!=C_(1,1), although these positions have the same index sum. It is not Hankel. The evidence reconstructs and writes the exact nonzero rational difference, whose three-valuation is 89. Thus entrywise automatic structure alone does not close the Schur or Smith recursion. A successful dyadic argument must control the coupled matrix/resolvent states, rather than silently treating the complement as another moment matrix. That extended estimate is unproved here.

This is the precise failure of the straightforward dyadic repair, not a theorem forbidding finite matrix systems. It leaves a specific arithmetic input: prove (SI), or a comparably sufficient bound for the actual coupled Schur states, on the desired growing windows. The already false mu<=0 bound cannot be that input.

## Ordinary height of the replacement

There is a useful height estimate which does not involve the complete quadratic-exponent heads. Clearing only a three-adic unit from one four-mode entry gives the integer

    R_k=7*2^(42+30k) m_k
       =7*2^(42+30k)
        -17*2^(19+20k)*3^(13+6k)
        +7*2^(18+10k)*3^(14+16k) W_(k-1)
        -17*3^(24+22k) W_(k-1).                 (RH)

Let

    B0=2^10*3^16,
    C0=7*2^42+17*2^19*3^13+21*2^18*3^14+51*3^24.

Each of the four geometric bases in (RH) is at most B0, and W is at most three. Thus |R_k|<=C0 B0^k. The clearing factors split into row and column factors and are units at three. If det M!=0, the integer determinant and the Leibniz bound give

    v3(det M)<=log_3(d!)+d log_3 C0
                  +(16+10log_3 2)d(b+d-1).     (HB)

**Standing: proved.** Every permutation has total index d(b+d-1), so the stated bound follows without replacing a selected determinant by its shortest-vector sample. Twenty rational entries verify the clearing identity by a separate calculation within the author evidence.

On a family satisfying (SI), (HB) is an upper bound for the complete ternary determinant valuation and (CP) gives its exact original coefficient minimum. At b=O(d) this is quadratic, including singular W. This settles that part of the bill conditionally on an explicit inverse predicate involving only four modes. It does not bound the full six-free content C6 or E, binary singular cancellation, or the price of displaced placements in Hasse derivatives. Nor does it prove (SI): using this height bound itself to control the inverse is too weak.



## Integrality and controls

Every polynomial uses one original X. At a positive integer M, a nonzero value obeys v2(P(M))<=log2||P||_1+deg(P)log2 M. A formal source or independent finite realizers do not supply one such M. The seed-seven zero Delta(s)=9(s-7)/4096 remains an actual zero. The signed 3x-1 cycle through five changes the sign guard, and multiplier five changes the prime costs; neither bounded-depth control cycle has this growing grammar. No displayed ternary formula is transferred to multiplier five. The arbitrary-H1 supplier and six-free content estimates remain open.
