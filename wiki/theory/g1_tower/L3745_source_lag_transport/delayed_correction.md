---
name: theory/g1_tower/L3745_source_lag_transport/delayed_correction
desc: A delayed Toeplitz correction preserves the causal output but has exponential multiplier cost at an actual ternary character; full-energy scalar minimization pays the direction.
tags: []
sources: []
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3745_source_lag_transport/delayed_correction

***

Use the source notation of the [proof](_proof.md). The homogeneous
odd reference and its defect are

    H=f_0(u^2)I+u^c J L(f(u^a)),
    E=J L((1-p)d),       L(f(u^2))=H+E.

H and E are Toeplitz and commute; H has a nonzero constant term and
is invertible as a finite causal matrix. For the two-run prefix
1^D 0 1^D 0, set m=D+1 and K=2m. Then E=d_D J^m. Consequently
Z=H^(-1)E satisfies Z^2=0. Starting with h^(0)=1-s, define

    h_op=(I-Z)h^(0).

It is normalized and (H+E)h_op=Hh^(0) in the first K output rows.
This equality does not pay the multiplier norm or any later row.

## A literal integer family

For every D>=2 choose a positive M with

    M=(2^(D+1)-1)3^(-D) mod 2^(D+2),
    n=2^D M-1=0 mod 3.

Among three successive representatives for M, one satisfies the
second condition. M is odd, so n has initial depth D. After D odd
steps x_D=3^D M-1 has 2-adic valuation one; the next state satisfies
v_2(x_(D+1)+1)=D. The source therefore has the asserted exact finite
word. This construction does not give a globally present-dominated
pair for every D, or a single source for all D.

Take a=3, c=1 and u=omega, a primitive cube root. Since n=0 mod 3,
the causal symbols are

    H(s)=1+omega(s+...+s^(K-1)),
    F_K(s,omega^2)=H(s)+(omega^2-omega)s^m.

Put d=omega^2-omega and alpha=1-omega, so |alpha|^2=3. Causal division
through degree m-1 gives

    h_op=1-s-d s^m [(1-s)^2/(1-alpha s)]_(degree<m).

The bracket's coefficients are 1, omega^2, and
omega^2 alpha^(j-2) for 2<=j<=D. Its support is disjoint from 1-s,
so geometric summation gives

    ||h_op||^2=(13+3^D)/2,
    ||h_op||^2+||P_(degree<K)(F_K h_op)||^2=(21+3^D)/2.  (1)

Indeed the retained output H(1-s) has coefficients 1 and omega-1
and hence squared norm four. By contrast full convolution gives

    (1-s)F_K=1+(omega-1)s+d s^m-d s^(m+1)-omega s^K,
    ||1-s||^2+||(1-s)F_K||^2=13.                       (2)

Thus even the multiplier cost of the output-preserving construction
grows exponentially. The fixed actual source n=9785245695 has D=16
and n=0 mod 3; L3743 certifies its global present-domination. Exact
complete convolution at this character gives squared multiplier norm
21523367, causal energy 21523371 and full energy 1355965180.
The complete comparison (2) still costs thirteen.

These evaluations concern a single character, a set of Haar measure
zero. They do not establish any lower bound for a spatial average.
The arbitrary-D family also changes the integer source. Neither
qualification can be discarded in an H1 argument.

## A paid scalar repair

Let v=H^(-1)E h^(0), so v_0=0. Instead of forcing the output, use
h_beta=h^(0)-beta v and evaluate the full finite graph product. With
the inner product conjugate-linear in its first entry, put

    A_v=||v||^2+||F_K v||^2,
    b_v=<v,h^(0)>+<F_K v,F_K h^(0)>.

If v is nonzero, its optimal scalar is beta=b_v/A_v, and the full
energy is E_full(h^(0))-|b_v|^2/A_v. If v=0, use beta=0. This keeps
h_0=1, includes all multiplier and terminal coefficients and never
costs more than the trial. In the causal version of (1) the optimal
scalar is 12/(21+3^D); the complete scalar is different.

The exact complete scalar minima at the retained characters are:

| n | D | minimum |
| --- | --- | --- |
| 9785245695 | 16 | 5861508928/451990579 |
| 28421783759099645432693444557934690303 | 64 | 271/28 |
| 1389551251442853499286191874285007536127 | 64 | 270852249919740329245645015082272/20847366051775968656851226613493 |

The second source is 2 mod 3, so its reference H=omega sum_(j<K)s^j
has different inverse behavior: h_op has squared norm twenty, causal energy
twenty-one and full energy eighty-five; the unchanged 1-s costs ten.
The third is only a finite-word source of the construction above.
The [exact checker](evidence/_index.md) verifies the word, causal
division, complete convolution and scalar minimum for all three.

The scalar repair is a valid direction, not an all-level estimate.
The full covariance repair of the [proof](_proof.md) permits every
zero-first-coordinate direction and retains the same complete cost
requirement.
