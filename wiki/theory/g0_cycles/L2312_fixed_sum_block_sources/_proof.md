---
name: theory/g0_cycles/L2312_fixed_sum_block_sources/_proof
desc: "Independent 12/21 blocks give literal fixed-sum sources, exact digit atoms, and bounded height occupation."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:23:44Z
---

# theory/g0_cycles/L2312_fixed_sum_block_sources/_proof

Use the literal-source, norm, and original-coefficient conventions in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|the block-completion formulation]].

## The exact fixed-sum product law

Let each free block be 12 or 21, selected by an independent fair bit epsilon_r. At block endpoints,

```text
y_(r+1)=(9*y_r+5+2*epsilon_r)/8.
```

Put alpha=9/8. Follow M such blocks by zero or one fixed exponent-one row and one fixed closing exponent D>2. Choose the total K,E so rho=3^K/2^E<1. Every flip preserves K,E and the multiplier rho. There is a unique positive closed rational source for every bit word. Its rows have their literal exact two-valuations, since 2^E-3^K and every cyclic forcing numerator are odd. These sources are actual closed rational cycles, not independent residues or real surrogates.

Their common denominators are prime to six, and all state numerators are prime to six. The unique exponent D makes the word primitive. Properness is checked on the finite test sources and can also be forced in the existence argument below; it is not inferred merely from positivity or primitiveness.

All endpoint states are positive affine functions of the bits. The ratio of their maximum to minimum over all bit words is at most 7/5, because every changing block translation varies between 5/8 and 7/8 and all cyclic Green coefficients are positive. A label inside a block has the same bound after its own bit is fixed. Therefore, after conditioning the at most C label-containing block bits, each of C actual labels has at most two possible absolute heights. Include their finite height patterns and, for equal-height fallback triples, their finite literal orders. Every actual primitive original vector is then in a finite candidate union. No event fixing the whole height vector, and no probability denominator for an exponent-sum event, is used.

The minimum can tend to infinity uniformly over the bits. If the fixed closing tail has affine map A*y+B, write b0=B/A, equal to 1/3 or 5/9. Direct summation gives

```text
y0=rho/(1-rho) * [sum_(r=0)^(M-1) alpha^(-r-1)*(5+2*epsilon_r)/8
                 +b0*alpha^(-M)].
```

The bracket lies between 5*(1-alpha^(-M))+b0*alpha^(-M) and 7*(1-alpha^(-M))+b0*alpha^(-M). Thus taking rho upward to one makes every state large. Interior states are at least 3*y_r/4.

The first M future blocks distinguish all 2^M values of y0 modulo 2^(3M), by the digit argument below. The real interval occupied by y0 has length at most 2*rho/(1-rho). Consequently

```text
P(y0 is an integer) <= (2*rho/(1-rho)+1)*2^(-M).
```

This supplies a proper-source alternative without assuming L526. For any small positive interval of E-K*log2(3), there are arbitrarily large odd K in that interval: log2(3) is irrational, and its odd-index rotation is dense. The elementary density proof uses a nonzero arbitrarily small difference between two of N+1 fractional parts, whose successive multiples form an arbitrarily fine net; deleting a finite initial segment preserves density. Choose the interval first and then K large enough. The closing exponent is then positive, unique and greater than two. Hence high minimum, primitiveness, and a proper-source probability close to one are compatible. This does not prove any supplier-avoidance event.

### Exact digit atoms

Future inversion is y_r=(8*y_(r+1)-5-2*epsilon_r)/9. The first differing bit among m future blocks changes the residue with two-valuation 1+3r, below 3m. Thus every residue modulo 2^(3m) has probability at most 2^(-m), when those m whole blocks are fresh. The analogous past expansion has first differing three-valuation 2r, so every residue modulo 3^(2m) at an endpoint has probability at most 2^(-m) from m fresh past blocks. The fixed closing exponent is not counted as a random block.

Both bounds were checked exactly on all 256 eight-block sources, for all depths one through eight. At each depth the largest atom is exactly 2^(8-m) of 256. This is a fixed-sum product law, so there is no hidden sum-conditioning cost.

## Height occupation and temporal localization

Every label in a free block has value between (3/4)*y_r and 2*y_r, and y_(r+1)>=(9/8)*y_r. If two labels have heights differing by at most L, their block indices differ by less than 6*(L+3), since (9/8)^6>2. Their temporal span is therefore at most

```text
J_L=12*L+39.
```

The harmless slack includes the optional final exponent-one row. This bounds the span between the first and last of any collection in a height band of width L. Also (9/8)^15>16/3, so at most fifteen free blocks, hence thirty free labels, lie in a single height bin. The fixed tail adds at most two labels.

This proves the occupation premise missing from the arbitrary-word model. It does not assert it for all closed sources or for the older ascending-and-descending sparse source.

There is also a deterministic counting consequence. Relative to the all-zero-bit source, each actual label's height has at most three possibilities (an endpoint varies by at most 7/5, and an interior label by at most 14/5). Thus the number of bounded original presentations with maximal possible height H is at most a fixed constant times (H-h_min+3)^3, with constants independent of K; multiply by the fixed incidence, ordering and multiplier choices. An exponential failure estimate in H would now be summable independently of K. Such a uniform failure estimate is still missing, especially at the closing boundary and for norm gaps.

This presentation count uses every presented label, including a label with
zero coefficient. The real-margin theorem uses active height. A union bound
based on that theorem must remove duplicate inactive-label presentations or
otherwise reconcile the two height parameters. No completed union bound is
claimed here.

## Verification and controls

This is a complete author-recorded argument for the stated restricted claim. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared replay]] specifies each finite test, retains its input words, and checks the four literal integer controls. No finite sample is used as an induction or a global exclusion.
