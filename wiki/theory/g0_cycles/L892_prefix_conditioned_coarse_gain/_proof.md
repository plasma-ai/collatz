---
name: theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_proof
desc: |
  Exact prefix conditioning leaves two fixed-weight suffix factors;
  a uniform binomial entropy bound and coarse integer multiplicity
  give an explicit gain on every such fiber, with no rejected mass.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_proof

***

This is Plasma AI's author-recorded proof of
[[theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_index|L892]].
Use the notation and counting norms of its statement.

## Conditional laws and their literal addresses

By [[theory/g0_cycles/L890_dyadic_carry_address_covariance/_index|L890]],
the remainder `R` identifies the length-`t` prefix `p`. For its weight
`i`, the exact composition identity gives

\[
 S(u)=3^{j-i}S(p)+2^tS(s),\qquad
 S(uv)=r+2^t\bigl(c+\alpha S(s)+2^LS(v)\bigr).          \tag{1}
\]

Here `r,c,L,l` are precisely those on the card. Both `r` and `c`
are determined by `p`; `0<=r<2^t` and `c>=0`. Each prefix occurs
with probability `Np/Nu`, and its suffix is uniform at length `L`,
weight `l`, independently of the unchanged right word `v`. These
are pre-closure conditional laws, not laws conditioned on divisibility.

The bounds `j/a in [1/2,2/3]` from
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889]]
and `0<=i<=t<=a/4` imply

\[
 \frac13\le\frac{j-i}{a-t}\le\frac89.                 \tag{2}
\]

They hold for every binary length-`t` prefix. In particular all
`2^t` prefixes are valid, and all `2^t` remainders occur. No prefix
in this range has a singleton suffix.

## A uniform conditional gain

Binary entropy is at least `h(8/9)>1/2` on `[1/3,8/9]`.
The strict inequality is equivalent to `3^12>2^19`. Applying the
same binomial-mode bound as L889 proves

\[
 N_p\ge\frac{2^{L/2}}{L+1}
       \ge\frac{2^{3A/16}}{a+1},\qquad
 N_v\ge\frac{2^{9A/20}}{a+1}.                         \tag{3}
\]

At `h=floor(A/16)` and `V=2^h`, the right dilation `2^L` is
divisible by `V`, so rounding (1) gives exactly

\[
 Z_p=\left\lfloor\frac{c+\alpha S(s)+2^LS(v)}V\right\rfloor
    =X_p+Y_p.                                        \tag{4}
\]

The integer `c` causes no omitted carry in (4): it is kept inside
the left floor. Since `alpha>=3^(a/2)>2^(3a/4)>V`, distinct
left suffix carries stay distinct after this floor. Both child laws
are therefore uniform, with norms `Np^(-1/q')` and `Nv^(-1/q')`.

The integer `alpha S(s)+2^LS(v)=S(sv)` is injective on these
fixed-weight suffix pairs by the parity argument in L889. Adding `c`
preserves injectivity. A width-`V` interval contains at most `V`
integer values, and therefore the largest atom of `law(Zp)` is at
most `V/(Np*Nv)`. The probability norm inequality used in L889
and (3) now give

\[
 \begin{split}
 \|\operatorname{law}(Z_p)\|_q
 &\le\left(\frac V{N_pN_v}\right)^{1/q'},\\
 \frac{\|\operatorname{law}(Z_p)\|_q}
 {\min(\|\operatorname{law}(X_p)\|_q,
        \|\operatorname{law}(Y_p)\|_q)}
 &\le\left(\frac V{\min(N_p,N_v)}\right)^{1/q'}
 \le(a+1)^{1/q'}2^{-A/(8q')}.                          \tag{5}
 \end{split}
\]

For `A>=128`, L889's inequality `log_2(A+2)<=A/16` shows that
the last factor is at most `2^(-A/(16q'))`. Thus the polynomial
prefactor can also be removed with an explicit threshold. No
regular-subset assertion or asymptotic inverse theorem occurs here.

## Support, residue and exact phase

L889 bounds the full carry by `2^M`. Formula (1) therefore gives
`c+alpha S(s)+2^L S(v)<2^(M-t)`. Both summands in (4) are
nonnegative and their sum is less than `2^(M-t-h)`. This proves
the stated common normalization and absence of wrapping.

The remainder in (4) is

\[
 E=(c+\alpha S(s))\bmod 2^h,\qquad
 S(uv)=r+2^t(2^hZ_p+E).                               \tag{6}
\]

Subtracting `c` and multiplying by the inverse of odd `alpha`
modulo `2^h` recovers `S(s) mod 2^h`. L890 then recovers exactly
the first `h` bits of the suffix. Thus `E` is an additional binary
address, correlated with `Zp`. The proof of (5) makes no claim
about that correlation, or about a conditional norm after `E` is
also fixed. The exact closing test remains
`D divides r+2^t(2^h Zp+E)`.

For a signed computation, average this exact test over all prefixes
with probabilities `Np/Nu`. For the centered phase use
`2r+2^(t+1)(2^h Zp+E)-3D` at the global `D`. Every prefix and
all repeated full words remain present. This supplies a conditional
analytic input with specified retained addresses, but the estimate of
that signed aggregate is a separate open link.
