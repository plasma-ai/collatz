---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/quiet_truncation
desc: "Global logarithmic content truncation, exact aliases and full-gap quiet coverage."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/quiet_truncation

***

The following consequence of the retained author lemmas is sufficient:

**Logarithmic canonical truncation.** There is an absolute A such that, with
probability 1-o(1), every nonzero original canonical form or ordinary pair has

```text
v3(D*T) <= A log(K+2),
```

and every such **nonaligned** form has

```text
v2(D*T) <= A log(K+2).
```

Proof from L8572, L8573, L8579, L8584 and their type transport in L8585:
choose r=A log(K+2). For sufficiently large K, r<=k0. Take A large enough
also to meet the ternary requirement r>=2^24(kappa+1), since
kappa<=O(log K). Each paid fixed-recipe window has m>=c r-O(1) complete
blocks. Conditioning on the types gives mass 4^-U; averaging gives
(5/8)^m. There are only polynomially many canonical label/height recipes.
Increasing A makes the sum O(K^-2), with room for all constants.

The ternary exception has a short closing support L<epsilon*r and needs
joint wrap content >=r/2. On the *single simultaneous good event* of L8584,
that content is <=C(L+1)+C log(K+2). Choose epsilon<1/(8C), then A large
enough that this is less than r/2. The wrap failure is charged once, with
probability O((log K)^3/sqrt(K)+K^-4). This proves the displayed global
truncation. For r=A log K, constants must be selected explicitly in this order;
log K=o(r) is not available.

**Standing: proved at the retained lemmas' author scope.** This is not an
unconditional fixed-recipe exponential tail at every large threshold.
The stronger unconditional C-T display remains **unproved here** because the shared
wrap exceptional event has not been assigned an exponential-in-threshold
bound. The weaker global event suffices for nonaligned quiet recipes.

The first type-average test enumerates eight free exterior bits and gives
exactly E(4^-U)=(5/8)^8. Its finite check supports the interface, not the
asymptotic theorem. Aligned binary content is explicitly excluded below.

## Exact aliases and full-gap coverage

For actual normalized forms, write

```text
N(T_i)=m_i/D,  m_i positive odd and prime to three.
```

Hence D*Z=m_1-m_2 is even. If every cluster slope vanishes, all that remains
is a sum of local affine offsets with coefficients in Z[1/6]. Therefore

```text
Z in Z[1/6] intersect (2/D)Z = 2Z,
```

because gcd(D,6)=1. It cannot be a distinct gap of modulus below two.
**GAP Z0 is closed**, directly by the alias argument already held in
L2322. There is no nonzero small constant class to count once per lower
recipe. More generally, an exactly zero cyclic-reference slope at *any*
reference excludes a distinct close actual gap.

The finite test builds 3654 actual ordinary-pair/canonical presentations
on the first 28 rows. Its 1841 equal-slope comparisons all have zero gaps.
The proof covers nonzero even constants as well; the sample found none and
does not establish their absence.

## Quiet bottom-separated elimination

Fix a complete proposed six-label recipe and condition as in L8599. Put
l_i=c_i*mu_i*x0, P=sum l_i and tau_r=sum_(i>r) l_i. The response in gap r
obeys x0*R_r=tau_r+rho*P/(1-rho). Call the recipe quiet if each gap has
fewer than T_q=C log(K+2) usable free blocks, with usability threshold28/25.

On a simultaneous type event of probability1-o(1), every sufficiently long
physical interval has a fixed positive fraction of free blocks. This follows
by a Chernoff bound and a union over at most K^2 intervals. The T_q-th free
block from the lower end of a long gap is therefore within O(T_q) rows and
height of that end. Since the absolute responses decrease along a gap, its
response is below28/25. The exact identity

```text
nu_B=(x0+delta_B)/(64*x_(q+4)),  delta_B>=0,
```

gives the tail estimate

```text
|tau_r+rho*P/(1-rho)| < 72*x_(q+4)
                        <= C1*2^(h(lower end)+C2*T_q).
```

Include both exterior gaps and the at most five internal gaps. One of eight
successive scale bands is empty. Its short scale Theta and long scale
Gamma*Theta give clusters of height span O(Theta), and, by positive block
growth with bounded endpoint corrections, exponent span at most C3*Theta.
Take the first scale to be a sufficiently large fixed multiple of log K
and Gamma a sufficiently large absolute constant. These choices absorb the
content allowance and C2*T_q; no fixed numerical value for Gamma is needed.

If the bottom gap is long, its tail bound gives
|P|<=C4*2^(C2*T_q), because x0*(1-rho) is bounded. Combining this with each
internal tail bound gives |tau_r|<=C5*2^(h(lower end)+C2*T_q).
For the highest cluster, write its linear part as s*mu_base*x0. The forward
normalized offset is uniformly bounded by block growth, so
mu_base*x0>=x_base/2 eventually. If its incoming height gap is G, then
|s|<=C6*2^(-G+C2*T_q). On the other hand, a nonzero cluster slope belongs to
2^(-s_max-E_span)*3^(-t_max) Z, and hence has modulus at least
2^(-s_max-E_span)*3^(-t_max). The logarithmic truncation and scale choices
make these inequalities incompatible. Thus its slope is zero. Remove that
linear part and descend through the clusters. The bottom-cluster conclusion
follows in the same way from the bound on P and the long bottom gap.

Every cluster slope is therefore zero, so alias spacing excludes a distinct
close gap. This pays the stated quiet bottom-separated, both-nonaligned
class at author standing, on the simultaneous truncation and type events.
Aligned binary content is not covered by this argument.

Two coverage repairs are necessary before using this as an assembly:

* The original pigeonhole used only the at most five internal gaps, but then
  split the bottom gap into short or long. The bottom gap can occupy the
  omitted scale interval. Include both exterior gaps as well: at most seven
  gaps avoid one of eight scale intervals. After bounded endpoint corrections,
  all gaps are then genuinely short or long. The low-height cutoff increases
  to O(log K) with a larger fixed constant when Gamma is fixed.
* A high binary carrier can be aligned. L8586 pays its stated genuine
  matched-top intersection class and both-aligned norm spacing; it does not
  classify every unmatched gap with one aligned form. Add **GAP A** for
  that class. The global truncation in the logarithmic truncation event does not pay it.

The PS witnesses in L8565-L8566 are not BOD draws. Transporting their fixed
cylinders would change the orbit and its actual normalizers. Moreover their
finite heights are below the literal enormous O(Gamma^8 log K) cutoff, so
they do not test the separated-cluster asymptotic claim with its stated
constants. They remain valid regressions at their own scopes: support-local
certificates and unrestricted deletion-loss bounds stay refuted. No BOD
classification of those PS witnesses is asserted.


## Supporting scopes

[[theory/g0_cycles/L8572_one_drop_local_prime_tails/_index|L8572 supplies local single-prime tails]].

[[theory/g0_cycles/L8573_one_drop_binary_reset/_index|L8573 supplies the nonaligned binary reset]].

[[theory/g0_cycles/L8579_one_drop_ternary_localization/_index|L8579 supplies ternary localization]].

[[theory/g0_cycles/L8584_mixed_wrap_content/_index|L8584 supplies simultaneous wrap content]].

[[theory/g0_cycles/L8585_mixed_canonical_carriers/_index|L8585 supplies type-conditioned transport]].

[[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies exact alias spacing]].

[[theory/g0_cycles/L8586_mixed_matched_top_gaps/_index|L8586 supplies the matched-top and aligned scopes]].
