---
name: theory/g1_tower/L3749_dilation_weight_limits
desc: "Dilation averages flatten distinct-state graph weights to the unfiltered cost; fixed widths retain the period-two resonance, leaving intermediate growing widths unresolved."
tags: []
sources: []
id: L3749
statement: |
  For an integer graph F_m(s,u)=sum_(t<m)s^t u^x_t and odd a>=3,
  put W_(m,K)=1+(1/K)sum_(j<K)|F_m(s,u^(a^j))|^2 and
  D_m(s)=sum_(t,r<m; x_t=x_r)s^(t-r). In normalized Haar L2(T^2),
  ||W_(m,K)-(1+D_m)||_2<=m(m-1)/sqrt(K).
  For V_m=1+|F_m(s,u^2)|^2 and
  B_m(W)=integral log W+log integral(V_m/W), distinct states imply
  B_m(W_(m,K))->log(m+1) as K tends to infinity.
  Writing A=m(m-1)/sqrt(K) and J=A(1+m^2)/(m+1), if J<=1/2 then
  |B_m(W_(m,K))-log(m+1)|<=A+2J. In particular the difference tends
  to zero along distinct-state prefixes when K_m/m^6 tends to infinity.
  For repeated states the fixed-m limit is integral_s log(1+D_m(s));
  for a pure period-p graph with p distinct states and m=pL it is at most
  log(2+2p). In contrast, for the actual ternary source 1 and every fixed
  K>=2, exp(B_N(W_(m,K)))=Theta_K(log N) as N tends to infinity,
  with m=N or N-1. Neither assertion excludes intermediate growing widths.
status: proved
tier: 0
depends_on: [L3747]
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:21:04Z
---

# theory/g1_tower/L3749_dilation_weight_limits

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3749_dilation_weight_limits/_proof|_proof]]: Integer Fourier overlap counts prove flattening and its quantitative regime; a full Haar resonance proof excludes fixed widths on one actual cycle.

[[theory/g1_tower/L3749_dilation_weight_limits/evidence/_index|evidence/]]: Direct and grouped exact Fourier counts verify the finite overlap formula and the retained ternary and periodic witnesses.

***

**Standing.** Author-recorded, tier zero. The [proof](_proof.md) supplies
the limit, quantitative regime, periodic controls and fixed-width failure.
The [evidence](evidence/_index.md) independently compares grouped frequency
counts with direct Fourier coefficients on exact finite prefixes.
No independent review or H1 upper estimate is claimed.

**Dependency roles.** [[theory/g1_tower/L3747_normalized_outer_prices/_index|L3747 supplies the normalized weight price and the two-channel periodic upper bound]].
The Fourier counting and width estimates are derived here.

## Roadmap

The fixed-width and sufficiently large-width regimes are settled at author
standing. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/outer_weights|Intermediate source-conditioned widths]]
still need a coupled correlation and reciprocal-ratio estimate on the
same hypothetical H1 source. Neither a variance bound alone nor a sequence
of different finite sources supplies it.
