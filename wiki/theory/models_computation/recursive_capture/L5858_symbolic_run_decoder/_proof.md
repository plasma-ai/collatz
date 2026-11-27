---
name: theory/models_computation/recursive_capture/L5858_symbolic_run_decoder/_proof
desc: "Exact author argument and scope for L5858."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5858_symbolic_run_decoder/_proof

***

This is an implementation and proof of a finite inner operation. It does not
change the scope of the shared -3 companion query or prove a paying suffix occurs.

Use w=x+1, so o(w)=3w/2, u(w)=(3w+1)/4, p(w)=(w+1)/4. Let a word B begin
with u or p, have counts (a_B,b_B), and B(0)=c/2^b_B, with c positive odd.
For f_k=p o^k B, k>=1,

    f_k(-2) = (c*2^(k+2)-3^(k+a_B))/2^(k+b_B+2).

Its denominator is exact. Every reduced candidate head has counts
(a,b)=(k+alpha,k+beta), with

    b_B+2 <= beta <= b_B+5,
    a_B+1 <= alpha <= beta,
    2(beta-b_B-2)-3(alpha-a_B) < 0.

The denominator bound is the retained first-departure bound; the last inequality
is the exact shared-reserve price test. Removing initial whole ou loops does
not change that price. There are only finitely many count pairs.

For a fixed count pair, the required forward offset numerator for the unique
count decoder is

    D = 3^k A_0 + 2^k C,
    A_0 = 2*3^alpha - 3^a_B * 2^(beta-b_B-2),
    C = c*2^(beta-b_B) > 0.

After consuming a head prefix of binary cost t, maintain

    D_current = 3^k A + C*2^(k-t),
    a_current = k+alpha_current,
    b_current = k+beta_current,
    t = beta-beta_current.

Here A is a rational with denominator a power of 3. Every operation below is
exact; no enormous 2^k or 3^k is materialized.

If A>0, let v=v2(A). Once k is above an explicit finite threshold, the second
summand is divisible by 2^(v+2). The decoder must first consume v letters o.
Their updates are A<-A/2^v, alpha_current<-alpha_current-v and
beta_current<-beta_current-v. With the new A odd in Z[1/3], the next letter is
uniquely determined by

    p if A-3^alpha_current = 0 mod 4,
    u if A-3^(alpha_current-1) = 0 mod 4.

These are the two possible odd residues. The updates are respectively

    p: A<-(A-3^alpha_current)/4; beta_current<-beta_current-2,
    u: A<-(A-3^(alpha_current-1))/4;
       alpha_current<-alpha_current-1; beta_current<-beta_current-2.

The parameter thresholds also ensure the needed current a,b counts are
nonnegative. Their exact maximum is retained by the algorithm.

If A<0, nonnegativity of the required offset imposes

    (2/3)^k >= (-A)*2^t/C,

so k is bounded above effectively. There is no eventual head on this branch;
these finitely many k are handled by the ordinary exact decoder.

If A=0, write v_C=v2(C). The remaining forced odd run has length k-t+v_C.
After it, the remaining query is the fixed finite one

    a_rem = alpha_current+t-v_C,
    b_rem = beta-v_C,
    D_rem = C/2^v_C.

The result is either no head or one template

    H_k = prefix o^(k+shift) suffix,

with a sufficient lower bound on k. The two affine coefficients are then checked
symbolically: suffix(0)=B(0), and the coefficient of (3/2)^k agrees exactly.

**Termination measure.** At every non-o step the nonnegative integer
b_current-a_current decreases by 1 or 2. Between two such steps the nonzero
coefficient A permits only its finite v2(A) odd run. The A=0 event terminates
in a finite decoder. Thus at most beta-alpha+1 non-o decisions are needed.
Below the maximum recorded threshold, the complete ordinary decoder supplies a
finite fallback. This proves termination and completeness for every k at the
stated fixed B and count pair. It also shows there is at most one eventual
reduced template per count pair. This rank is explicitly INNER, not an outer
capture rank.
